# Joysticks

**Carbon-film potentiometer joysticks and PS4 TMR joysticks** use the factory settings. No soldering changes are needed. For other TMR joysticks, check the module’s supply polarity before choosing a resistor layout.

## Locate the resistors

Place the mainboard component side up, with the two adjacent ribbon connectors at the top and the MCU at the upper left. The cyan boxes mark the two sets of joystick resistors. **Use the same orientation for both joysticks. Do not mirror the diagram.**

```{raw} html
<figure class="installation-figure">
  <a href="_static/joysticks/mainboard.png" target="_blank" rel="noopener">
    <svg viewBox="0 500 2933 1900" width="100%" role="img" aria-label="Component side of the board. Cyan boxes at the bottom left and bottom right mark the joystick resistors.">
      <image href="_static/joysticks/mainboard.png" width="2933" height="2844"/>
      <g fill="none" stroke="#28e5ed" stroke-width="12">
        <rect x="405" y="1674" width="440" height="425" rx="30"/>
        <rect x="2245" y="1674" width="440" height="425" rx="30"/>
      </g>
    </svg>
  </a>
  <figcaption>Factory layout. Each joystick has four 0 Ω resistors, two at the top and two on the right. Select the photo to open the full-size image.</figcaption>
</figure>
```

## PS4 / PS5 / XBOX placement diagram

Each resistor sits on an L-shaped set of three pads. A **horizontal** resistor connects the left and right pads. A **vertical** resistor connects the upper and lower pads. Both orientations use the corner pad. Leave the third pad disconnected.

```{figure} ../images/joysticks/tmr-platform-polarity.svg
:alt: Both PS4 pairs are horizontal then vertical. PS5 reverses the top pair. XBOX reverses both pairs.
:align: center
:width: 100%

Red boxes mark changes from the PS4 factory layout. The + and − symbols indicate positive supply and ground, respectively.
```

Read the **top pair from left to right** and the **right pair from top to bottom**. H means horizontal and V means vertical.

| Joystick | Top | Right |
| --- | --- | --- |
| Carbon-film | H, V | H, V |
| PS4 TMR | H, V | H, V |
| PS5 TMR | **V, H** | H, V |
| XBOX TMR | **V, H** | **V, H** |
| Zhidong TMR | H, V | **V, H** |

For **Zhidong (致动) TMR**, check the module pinout first. Use the Zhidong row only if the top pins match the PS4 polarity and the right pins match the XBOX polarity shown above.

## Reposition the resistors

1. Disconnect power. Check each resistor against the table and leave correctly oriented resistors in place.
2. Remove each 0 Ω resistor that needs to change direction. Clean the pads and check for leftover solder bridges.
3. Rotate the resistor 90° and solder it across the other pair of pads in the same set. A small solder bridge across that pair can also serve as the link.
4. Check that only two pads in each set of three are connected. Repeat the check on the other joystick.

```{warning}
**Never connect both directions in the same set.** Joining all three pads can short the power supply and damage the mainboard.

Before applying power, use a multimeter to check for a **short between 3V3 and GND**. If you find a short, keep the board disconnected until you fix it.
```

## Example: Converting the PS4 default to PS5 TMR

Change only the top two resistors on each joystick. Just below the horizontal row of three holes, the **left resistor is vertical and the right resistor is horizontal**. Leave the two resistors beside the vertical row of holes in their factory positions.

```{figure} ../images/joysticks/ps5-tmr-closeup.jpg
:alt: PS5 TMR close-up. The top pair is vertical then horizontal. The right pair is horizontal then vertical.
:align: center
:width: 480px

One joystick after conversion to PS5 TMR. Use the same orientation for the other joystick.
```
