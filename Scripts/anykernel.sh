# AnyKernel3 Ramdisk Mod Script
# osm0sis @ xda-developers

## AnyKernel setup
properties() { '
kernel.string=BakaPong Kernel - BakaSU + SUSFS for Nothing Phone (2)
do.devicecheck=1
do.modules=0
do.systemless=0
do.cleanup=1
do.cleanuponabort=0
device.name1=Pong
device.name2=pong
supported.versions=13 - 17
supported.patchlevels=
'; }

# Shell variables
BLOCK=boot;
IS_SLOT_DEVICE=1;
RAMDISK_COMPRESSION=auto;
PATCH_VBMETA_FLAG=auto;

## AnyKernel methods
. tools/ak3-core.sh;

# show the slot being flashed (the BakaSU Manager can pick the inactive one after an OTA)
ui_print " " "Target slot: ${SLOT#_} ($BLOCK)";

## AnyKernel boot install
split_boot;
flash_boot;

## end boot install
