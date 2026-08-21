# Add project specific ProGuard rules here.
# You can control the set of applied configuration files using the proguardFiles setting.
# http://developer.android.com/guide/developing/tools/proguard.html

# Retrofit
-dontwarn retrofit2.**
-keep class retrofit2.** { *; }
-keepattributes Signature
-keepattributes Exceptions

# Gson
-keep class com.google.gson.** { *; }

# OkHttp
-dontwarn okhttp3.**
-dontwarn okio.**
-keep class okhttp3.** { *; }
-keep class okio.** { *; }

# Keep our model classes
-keep class a3_1_mod3_cs1.mounika.api.models.** { *; }