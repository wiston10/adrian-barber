plugins {
    id("com.android.application")
}

android {
    namespace = "com.adrianbarber.demo"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.adrianbarber.demo"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0-demo"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
}
