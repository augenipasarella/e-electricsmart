import os, re, glob

manifest = "android/app/src/main/AndroidManifest.xml"
if os.path.isfile(manifest):
    with open(manifest, "r", encoding="utf-8") as f:
        m = f.read()
    for perm in ["android.permission.POST_NOTIFICATIONS", "android.permission.VIBRATE"]:
        if perm not in m:
            m = m.replace("<application", f'    <uses-permission android:name="{perm}" />\n    <application', 1)
    with open(manifest, "w", encoding="utf-8") as f:
        f.write(m)

mains = glob.glob("android/app/src/main/java/**/MainActivity.java", recursive=True)
if mains:
    main_path = mains[0]
    with open(main_path, "r", encoding="utf-8") as f:
        src = f.read()
    pkg_m = re.search(r"package\s+([\w.]+);", src)
    pkg = pkg_m.group(1) if pkg_m else "com.sinarmas.electricsmart"
    helper_path = os.path.join(os.path.dirname(main_path), "NotifHelper.java")
    helper_java = f"""package {pkg};

import android.Manifest;
import android.app.Activity;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.media.RingtoneManager;
import android.os.Build;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import androidx.core.app.ActivityCompat;
import androidx.core.app.NotificationCompat;
import androidx.core.content.ContextCompat;
import com.getcapacitor.BridgeActivity;

public class NotifHelper {{
    private static final String CH_ID = "e_electricsmart_alerts";
    private final Activity act;

    public NotifHelper(Activity act) {{
        this.act = act;
        ensureChannel();
    }}

    public static void attach(BridgeActivity act) {{
        NotifHelper helper = new NotifHelper(act);
        try {{
            WebView wv = act.getBridge().getWebView();
            if (wv != null) wv.addJavascriptInterface(helper, "AndroidNotif");
        }} catch (Exception ignored) {{}}
        helper.requestPermission();
    }}

    private void ensureChannel() {{
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
            NotificationChannel ch = new NotificationChannel(CH_ID, "Notifikasi e-electricsmart", NotificationManager.IMPORTANCE_HIGH);
            ch.enableVibration(true);
            ch.setVibrationPattern(new long[]{{0, 250, 120, 250}});
            NotificationManager nm = (NotificationManager) act.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm != null) nm.createNotificationChannel(ch);
        }}
    }}

    @JavascriptInterface
    public void requestPermission() {{
        if (Build.VERSION.SDK_INT >= 33) {{
            if (ContextCompat.checkSelfPermission(act, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {{
                act.runOnUiThread(() -> ActivityCompat.requestPermissions(act, new String[]{{Manifest.permission.POST_NOTIFICATIONS}}, 9101));
            }}
        }}
    }}

    @JavascriptInterface
    public void showNotification(String title, String body, int notifId) {{
        try {{
            ensureChannel();
            Intent intent = new Intent(act, MainActivity.class);
            intent.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP);
            int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 23 ? PendingIntent.FLAG_IMMUTABLE : 0);
            PendingIntent pi = PendingIntent.getActivity(act, notifId, intent, flags);
            NotificationCompat.Builder b = new NotificationCompat.Builder(act, CH_ID)
                .setSmallIcon(R.mipmap.ic_launcher)
                .setContentTitle(title != null ? title : "e-electricsmart")
                .setContentText(body != null ? body : "")
                .setStyle(new NotificationCompat.BigTextStyle().bigText(body != null ? body : ""))
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setAutoCancel(true)
                .setSound(RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION))
                .setVibrate(new long[]{{0, 250, 120, 250}})
                .setContentIntent(pi);
            NotificationManager nm = (NotificationManager) act.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm != null) nm.notify(notifId, b.build());
        }} catch (Exception ignored) {{}}
    }}
}}
"""
    with open(helper_path, "w", encoding="utf-8") as f:
        f.write(helper_java)
    if "NotifHelper.attach(this);" not in src:
        if "super.onCreate(savedInstanceState);" in src:
            src = src.replace("super.onCreate(savedInstanceState);", "super.onCreate(savedInstanceState);\n        NotifHelper.attach(this);", 1)
        else:
            src = src.replace("class MainActivity extends BridgeActivity {", "class MainActivity extends BridgeActivity {\n    @Override\n    public void onCreate(android.os.Bundle savedInstanceState) {\n        super.onCreate(savedInstanceState);\n        NotifHelper.attach(this);\n    }\n", 1)
        with open(main_path, "w", encoding="utf-8") as f:
            f.write(src)
print("Native Android notification bridge patched.")
