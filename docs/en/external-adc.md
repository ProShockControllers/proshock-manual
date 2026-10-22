# External ADC (Optional)

```{important}
External ADC support is **expected to require firmware 0.8.0 or later**. This is a planned version; refer to the official firmware release notes for actual availability.
```

## ADC board close-up

```{figure} ../images/external-adc/board-closeup.jpg
:alt: Close-up of the external ADC board showing the chip, perimeter pads, and 6-pin ribbon connector.
:align: center
:width: 600px

External ADC board close-up.
```

## Installation

With the mainboard disconnected from power, follow these steps:

1. **Solder the ADC board:** solder it onto the mainboard in the position and orientation shown below.
2. **Connect the power wire:** run a wire from the ADC board's power connection to the **5V pad on the mainboard**. This is the blue wire in the photo.
3. **Insert the 6-pin ribbon cable:** insert it into the ADC board's 6-pin connector, matching the orientation shown in the photo.

```{figure} ../images/external-adc/installed.jpg
:alt: Installed ADC board near the lower center of the mainboard. A blue wire connects its power connection to the mainboard's left-side 5V pad, and a 6-pin ribbon cable enters the connector at the top of the ADC board.
:align: center

External ADC installation example. The blue wire connects to mainboard 5V; match the ribbon cable orientation to the photo.
```

After soldering, check that the joints are secure and that no unintended solder bridges connect adjacent pads. Confirm that the power wire connects to **5V** before powering on.

## Enabling it in the configuration portal

After installation and an update to firmware that supports the external ADC, open the [configuration portal](https://dash.proshock.pro/) and connect the controller:

1. Go to **Configuration → System** and find **ADC Sampling**.
2. Set **ADC Source** to **External ADC**.
3. Click **Apply**, then **Save**, and wait for saving to finish.

Once the external ADC is enabled, you can select **16–20-bit sampling precision under Sampling Depth** in ADC Sampling. Apply and save any changes.

If the option is unavailable, check whether your installed official firmware supports the external ADC.
