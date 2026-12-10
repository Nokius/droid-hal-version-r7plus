%define device r7plus
%define vendor oppo

# Manufacturer and device name to be shown in UI
%define vendor_pretty OPPO
%define device_pretty R7 Plus

# See droid-hal-version/droid-hal-version.inc for similar macros.
# Vibrator: kernel timed_output (sysfs); RGB notification LED
%define have_vibrator_native 1
%define have_led 1

%include droid-hal-version/droid-hal-version.inc
