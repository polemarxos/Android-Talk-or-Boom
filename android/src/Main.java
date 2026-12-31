package com.polemarxos.talkorboom;
import android.app.Activity;
import android.graphics.Color;
import android.graphics.Insets;
import android.os.Build;
import android.os.Bundle;
import android.view.*;
import android.webkit.*;
import android.widget.FrameLayout;
public class Main extends Activity {
  WebView w;
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    FrameLayout f = new FrameLayout(this);
    f.setBackgroundColor(Color.rgb(27, 16, 11));
    w = new WebView(this);
    w.setBackgroundColor(Color.rgb(217, 98, 43));
    w.setOverScrollMode(View.OVER_SCROLL_NEVER);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setTextZoom(100);
    w.setWebViewClient(new WebViewClient());
    w.setLongClickable(false);
    w.setOnLongClickListener(v -> true);
    w.addJavascriptInterface(new Droid(), "Droid");
    new Thread(() -> Updater.tidy(getApplicationContext())).start();
    f.addView(w);
    setContentView(f);
    if (Build.VERSION.SDK_INT >= 30) {
      f.setOnApplyWindowInsetsListener((v, in) -> {
        Insets i = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
        v.setPadding(i.left, i.top, i.right, i.bottom);
        return WindowInsets.CONSUMED;
      });
    }
    w.loadUrl("file:///android_asset/index.html");
  }
  /** what the page may ask from the phone: its version and the self update */
  private final class Droid {
    @JavascriptInterface public int code() { return (int) Updater.installed(Main.this); }
    @JavascriptInterface public void update(String url) {
      Updater.start(getApplicationContext(), url, (state, n) -> runOnUiThread(() -> {
        if (w != null) w.evaluateJavascript("window.salon&&salon.updated('" + state + "'," + n + ")", null);
      }));
    }
  }
  @Override public void onBackPressed() {
    w.evaluateJavascript("window.salon&&salon.back()", r -> { if (!"true".equals(r)) finish(); });
  }
  @Override protected void onDestroy() { WebView x = w; w = null; x.destroy(); super.onDestroy(); }
}
