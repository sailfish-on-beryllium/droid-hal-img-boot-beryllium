# LVM-capable boot/recovery images. Pattern:
# HADK factory.md on hadk.sailfishos.org ("Package an
# LVM-enabled bootloader"); the include and initrd come from mer-hybris/
# hybris-initrd (submodule `initrd`).
%define device beryllium

# mkbootimg values are those of the Android-built hybris-boot.img header
# (unpack_bootimg): base 0, kernel_offset 0x8000, ramdisk_offset
# 0x01000000, second_offset 0xf00000, tags_offset 0x100, page size 4096,
# header v0, os_version 10.0.0, patch level 2021-02. The kernel is
# Image.gz-dtb (BoardConfigCommon.mk), so no --dt. The cmdline is the
# Android one without video=vfb:... (the virtual fb0 breaks yamui/mce).
# jolla.test_mode and hybris_data are NOT part of it: the LVM initrd mounts the
# root itself.
%define mkbootimg_cmd mkbootimg --ramdisk %{initrd} --kernel %{kernel} --base 0x00000000 --kernel_offset 0x00008000 --ramdisk_offset 0x01000000 --second_offset 0x00f00000 --tags_offset 0x00000100 --pagesize 4096 --header_version 0 --os_version 10.0.0 --os_patch_level 2021-02-05 --cmdline "console=ttyMSM0,115200n8 earlycon=msm_geni_serial,0xA84000 androidboot.hardware=qcom androidboot.console=ttyMSM0 msm_rtb.filter=0x237 ehci-hcd.park=3 lpm_levels.sleep_disabled=1 service_locator.enable=1 swiotlb=2048 androidboot.configfs=true loop.max_part=7 androidboot.usbcontroller=a600000.dwc3 androidboot.selinux=permissive" --output

# Whole userdata is the LVM PV (VG "sailfish", LVs root and home); the factory
# image partition is the (retrofit dynamic) system partition.
%define root_part_label userdata
%define factory_part_label system

# panel0-backlight is the node mce uses on this device (the only backlight
# node). Its max_brightness is 4095; 500 is about 12 %, enough for the boot
# splash to be clearly visible.
%define display_brightness_path /sys/class/backlight/panel0-backlight/brightness
%define display_brightness 500

%define battery_capacity_file /sys/class/power_supply/battery/capacity

# Size of the root LV in MB; the initrd grows root to it on first boot (and
# factory-reset-lvm uses it), home gets the rest. The default of 2500 leaves
# too little room for an OS upgrade: a 5.1.0.11 -> 5.2.0.23 upgrade stopped
# with "needs 27MB more space on the / filesystem" on a 2.3G root. 5000 as in
# Jolla's droid-hal-pdx213-img-boot.spec (Xperia 10 III).
%define lvm_root_size 5000

%include initrd/droid-hal-device-img-boot.inc
