# Gyroscope (Optional)

## Choosing a module

Purchase a **ZY-MPU6050 module** and solder it onto the mainboard in the position and orientation shown below.

```{figure} ../images/gyroscope/zy-mpu6050-module.png
:alt: Front and back of a ZY-MPU6050 module: component side on the left, reverse side with pin labels on the right.
:align: center

Front and back of the ZY-MPU6050 module for identification when purchasing. See the installation photo below for soldering position and orientation.
```

## Soldering the module

1. Disconnect power from the mainboard.
2. Place the module on the designated footprint near the lower center of the mainboard. Check its orientation and pad alignment against the photo.
3. Solder the module pads individually, then inspect neighboring joints.

```{figure} ../images/gyroscope/zy-mpu6050-installed.jpg
:alt: ZY-MPU6050 module soldered near the lower center of the mainboard, showing its orientation and the joints on both sides.
:align: center

ZY-MPU6050 installation example. Match the module's position and orientation to the photo.
```

```{warning}
**Avoid accidental solder bridges.** Excess solder must not connect adjacent pads. Inspect the joints before powering on, and remove any unintended bridges first.
```

## Enabling it in the configuration portal

After soldering and inspection, connect the controller and open the [configuration portal](https://dash.proshock.pro/):

1. Find **Onboard Expansion**.
2. Select **Gyroscope**.
3. Click **Apply**, then **Save**, and wait for saving to finish.
