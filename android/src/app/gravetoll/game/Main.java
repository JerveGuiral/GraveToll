package app.gravetoll.game;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.graphics.Color;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.TextView;
import android.widget.Toast;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/** Gravetoll for Android: one full screen page that shows the game packed inside this app. Nothing is loaded from the internet. */
public class Main extends Activity {
    // A name that Android keeps for pages packed inside an app. It is never looked up on the network.
    static final String HOST = "appassets.androidplatform.net";
    static final String HOME = "https://" + HOST + "/index.html";
    private WebView web;
    private FrameLayout root;
    private long lastBack = -10000;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        Window w = getWindow();
        w.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = w.getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            w.setAttributes(p);
        }
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        root = new FrameLayout(this);
        root.setBackgroundColor(Color.rgb(5, 8, 12));
        setContentView(root);
        wide();
        try {
            open();
        } catch (RuntimeException e) {
            tell("Gravetoll needs Android System WebView. Turn it on or update it in the Play Store, then open the game again.");
        }
    }

    private void open() {
        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(5, 8, 12));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        web.setHorizontalScrollBarEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setUseWideViewPort(true);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setTextZoom(100);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        web.addJavascriptInterface(new Bridge(), "GravetollApp");
        web.setWebViewClient(new Pages());
        web.setRendererPriorityPolicy(WebView.RENDERER_PRIORITY_IMPORTANT, true);
        web.setHapticFeedbackEnabled(false);
        // A long press is a heavy swing in the game, so it only selects text where there is a box to type in.
        web.setOnLongClickListener(new View.OnLongClickListener() {
            @Override public boolean onLongClick(View v) {
                return web.getHitTestResult().getType() != WebView.HitTestResult.EDIT_TEXT_TYPE;
            }
        });
        root.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        web.loadUrl(HOME);
        web.requestFocus();
    }

    private void tell(String text) {
        TextView t = new TextView(this);
        t.setText(text);
        t.setTextColor(Color.rgb(243, 230, 204));
        t.setTextSize(18);
        t.setPadding(80, 80, 80, 80);
        root.removeAllViews();
        root.addView(t);
    }

    /** Hides the system bars. Swiping from an edge shows them for a moment. */
    private void wide() {
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override public void onWindowFocusChanged(boolean has) { super.onWindowFocusChanged(has); if (has) wide(); }
    @Override protected void onPause() { if (web != null) web.onPause(); super.onPause(); }
    @Override protected void onResume() { super.onResume(); if (web != null) web.onResume(); wide(); }

    @Override protected void onDestroy() { drop(); super.onDestroy(); }

    private void drop() {
        if (web == null) return;
        root.removeView(web);
        web.destroy();
        web = null;
    }

    /** Back pauses a raid or returns to the map. Twice in a row on the map or title closes the game. */
    @Override public void onBackPressed() {
        if (web == null) { finish(); return; }
        web.evaluateJavascript("window.appBack?appBack():'leave'", new ValueCallback<String>() {
            @Override public void onReceiveValue(String v) { if (v == null || !v.contains("stay")) leave(); }
        });
    }

    void leave() {
        long now = SystemClock.uptimeMillis();
        if (now - lastBack < 2500) { finish(); return; }
        lastBack = now;
        Toast.makeText(this, "Press back again to leave Gravetoll", Toast.LENGTH_SHORT).show();
    }

    static String type(String path) {
        String e = path.substring(path.lastIndexOf('.') + 1);
        switch (e) {
            case "html": return "text/html";
            case "js": return "text/javascript";
            case "css": return "text/css";
            case "webp": return "image/webp";
            case "png": return "image/png";
            case "mp3": return "audio/mpeg";
            case "ogg": return "audio/ogg";
            case "woff2": return "font/woff2";
            case "json": return "application/json";
            case "txt": return "text/plain";
            default: return "application/octet-stream";
        }
    }

    /** Answers every request of the page from the files in this app. */
    WebResourceResponse answer(Uri u) {
        Map<String, String> h = new HashMap<String, String>();
        h.put("Cache-Control", "no-cache");
        if (HOST.equals(u.getHost())) {
            String p = u.getPath() == null || u.getPath().length() < 2 ? "index.html" : u.getPath().substring(1);
            try {
                InputStream in = getAssets().open("web/" + p);
                String t = type(p);
                boolean text = t.startsWith("text/") || t.equals("application/json");
                return new WebResourceResponse(t, text ? "utf-8" : null, 200, "OK", h, in);
            } catch (IOException e) { /* not one of the game's files */ }
        }
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", h, new ByteArrayInputStream(new byte[0]));
    }

    class Pages extends WebViewClient {
        @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            String s = r.getUrl().getScheme();
            return "https".equals(s) || "http".equals(s) ? answer(r.getUrl()) : null;
        }
        @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !HOST.equals(r.getUrl().getHost()); }
        @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
            // The phone ran out of memory or the page crashed. Progress is saved, so start the page again.
            drop();
            new Handler(Looper.getMainLooper()).post(new Runnable() { @Override public void run() { if (!isFinishing() && !isDestroyed()) recreate(); } });
            return true;
        }
    }

    /** What the page may ask of the app: only the clipboard, for the progress code in the menu. */
    class Bridge {
        @JavascriptInterface public void copy(final String text) {
            runOnUiThread(new Runnable() { @Override public void run() {
                ClipboardManager c = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                if (c != null) c.setPrimaryClip(ClipData.newPlainText("Gravetoll progress", text));
            } });
        }
        @JavascriptInterface public String paste() {
            ClipboardManager c = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            ClipData d = c == null ? null : c.getPrimaryClip();
            return d == null || d.getItemCount() == 0 ? "" : String.valueOf(d.getItemAt(0).coerceToText(Main.this));
        }
    }
}
