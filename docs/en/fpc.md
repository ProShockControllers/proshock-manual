# Flex Cables

Use the original flex cable if you have one. For a DIY build, we recommend the ProShock open-source cable. Select any image to view it at full size.

````{container} fpc-option
**1. Original flex cable**

Install the cable directly. It supports analog triggers.

```{image} ../images/fpc/original-fpc.jpg
:alt: Original flex cable with button contacts on both sides and mainboard contacts in the center.
:width: 200px
```
````

````{container} fpc-option
**2. [ProShock open-source flex cable](https://oshwhub.com/helloworldztr/project_vedmiblb)**

Order **revision 2**. The edge contacts on revision 1 face the wrong way. For voltage-divider or microswitch triggers, fit two 10 kΩ resistors (0603) for L2 and R2. Leave both resistors off for TMR triggers.

After fitting the buttons and triggers, plug the cable into **FPC2** on the back of the mainboard. Keep the default settings.

```{image} ../images/fpc/proshock-fpc.webp
:alt: White ProShock open-source cable marked ProShock DS4 FPC in the center.
:width: 200px
```
````

````{container} fpc-hml
**Huaminglou (HML) flex cables** require a solder bridge and two changes in the configuration portal.

1. Disconnect power. In the close-up below, **bridge the separate pad to the left terminal of the 10K resistor** inside the red box. Leave the resistor in place.
2. Plug the cable into the **16-pin FPC2 connector** on the back of the mainboard.
3. Open **Configuration → System** in the [configuration portal](https://dash.proshock.pro/). Under Device Settings, set Flex Cable Mode to **HML**. Under Hardware Directions, enable **Invert for both L2 and R2**. Click **Apply**, then **Save**, and wait for the save to finish.

```{figure} ../images/fpc/hml-resistor-bridge.jpg
:alt: The red box marks the separate pad and the left terminal of the 10K resistor to bridge.
:width: 200px

Solder bridge
```

```{figure} ../images/fpc/hml-overview.jpg
:alt: HML DS4 FPC AIO cable with the connector end at the bottom center.
:width: 200px

HML cable
```

```{figure} ../images/fpc/hml-settings.png
:alt: Chinese portal with HML mode selected and inversion enabled for both L2 and R2.
:width: 200px

Portal settings
```
````

````{container} fpc-option
**Other flex cables**

Use a contact-to-connector adapter to connect the cable to the mainboard.

```{image} ../images/fpc/contact-adapter.jpg
:alt: Adapter mounted on the mainboard contacts with the flex cable attached at the top.
:width: 200px
```
````
