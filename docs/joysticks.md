# 摇杆

**碳膜摇杆和 PS4 TMR 摇杆**使用出厂配置，无需改焊。安装其他 TMR 摇杆前，请先核对模块的供电极性，再按下图选择电阻方向。

## 找到配置电阻

将主板元件面朝上，上沿两个排线座朝上，主控芯片在左上方。下图两个青色框分别标出两只摇杆的配置电阻。**左右两处都按图中方向看，无需镜像翻转。**

```{raw} html
<figure class="installation-figure">
  <a href="_static/joysticks/mainboard.png" target="_blank" rel="noopener">
    <svg viewBox="0 500 2933 1900" width="100%" role="img" aria-label="主板元件面。左右摇杆的配置电阻分别位于主板左下角和右下角的青色框内。">
      <image href="_static/joysticks/mainboard.png" width="2933" height="2844"/>
      <g fill="none" stroke="#28e5ed" stroke-width="12">
        <rect x="405" y="1674" width="440" height="425" rx="30"/>
        <rect x="2245" y="1674" width="440" height="425" rx="30"/>
      </g>
    </svg>
  </a>
  <figcaption>出厂配置。每只摇杆有四颗 0 Ω 电阻，上方两颗，右侧两颗。点击可查看原图。</figcaption>
</figure>
```

## PS4 / PS5 / XBOX 贴装图

每颗电阻对应三个呈 L 形排列的焊盘。**横装**连接左右两枚焊盘，**竖装**连接上下两枚焊盘。两种方向共用拐角处的焊盘，剩下的一枚留空。

```{figure} images/joysticks/tmr-platform-polarity.svg
:alt: PS4 的上方和右侧均为先横后竖。PS5 将上方改为先竖后横，XBOX 将上方和右侧都改为先竖后横。
:align: center
:width: 100%

红框标出与 PS4 出厂配置不同的位置。＋ 表示供电正极，− 表示地。
```

**致动 TMR** 请先核对模块引脚。若上方极性与 PS4 一致、右侧极性与 XBOX 一致，上方两颗电阻按 PS4 图安装，右侧两颗按 XBOX 图安装。

## 改焊步骤

1. 断开电源，对照贴装图逐颗核对电阻方向。方向正确的电阻保持原样。
2. 拆下需要换向的 0 Ω 电阻，清理原焊点，确认焊盘之间没有残留锡桥。
3. 将电阻旋转 90°，按图焊到同组的另一对焊盘上。也可以只用少量焊锡桥接这一对焊盘。
4. 逐组检查，每组三枚焊盘只能连通其中两枚。再核对另一只摇杆。

```{warning}
**同一组焊盘不能同时横接和竖接。** 三枚焊盘全部连通可能造成电源短路，损坏主板。

上电前用万用表检查 **3V3 与 GND 是否短路**。如有短路，请保持断电，排除故障后再上电。
```

## 实例：PS4 默认配置改为 PS5 TMR

每只摇杆只需调整上方两颗电阻。对照下图，横排三个通孔下方的**左边一颗竖装，右边一颗横装**。右侧竖排三个通孔旁的两颗电阻保持出厂方向。

```{figure} images/joysticks/ps5-tmr-closeup.jpg
:alt: PS5 TMR 改焊实拍。上方两颗电阻左竖右横，右侧两颗电阻上横下竖。
:align: center
:width: 480px

PS5 TMR 改焊后的单侧特写。另一只摇杆也按相同方向安装。
```
