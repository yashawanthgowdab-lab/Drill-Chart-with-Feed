# Momenta Drill Chart

Offline drilling speed and feed calculator for Momenta Innotech Pvt Ltd.

**Android debug APK:** Go to [Actions](../../actions/workflows/android.yml), select the latest successful **Build Android APK** run, then download the **Momenta-Drill-Chart-APK** artifact (ZIP). Extract `Momenta-Drill-Chart.apk` and install it on an Android phone. The workflow runs automatically on code pushes and can be run manually with **Run workflow**.

## Features
Single-drill quick calculator, full standard/tap-drill chart, custom diameter ranges, optional maximum machine RPM, coolant factor, editable material Vc/feed data, CSV export, print/PDF via browser print UI, local saved charts/favourites, and partial Kannada translation.

## Formulas
RPM = (1000 × Vc)/(π × diameter_mm); feed_mm_per_min = actual_RPM × feed_mm_per_rev. Off coolant reduces Vc/RPM by 20%; capped RPM recalculates actual cutting speed. 0.8 mm/rev is **custom** and triggers a diameter-specific warning when outside the illustrative feed interval.

## Warning
All machining defaults are **illustrative starting recommendations** and must be checked against the drill manufacturer's cutting data, machine rigidity, material, setup and hole depth before machining.

## Local development
```sh
npm install
npx cap add android
npx cap sync android
cd android && ./gradlew assembleDebug
```

No backend, accounts or paid APIs. Android builds are **debug-signed**, for internal testing/distribution; not Play Store releases. App data is kept on-device in localStorage. The installer and Android native printing/CSV saving require physical device validation. For browsers, PDF export uses print/save-as-PDF and CSV uses a Blob download. iOS PWA install uses Safari Share > Add to Home Screen when hosted on HTTPS. The GitHub workflow generates PNG app icons during the build. For GitHub Pages, publish the `www` directory contents at the repository root or configure an appropriate Pages build workflow.
