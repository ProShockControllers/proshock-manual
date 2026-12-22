# 排线

首选原装排线。如果想自己打样，推荐 ProShock 开源排线。点击图片可查看原图。

````{container} fpc-option
**1. 原装排线**

直接安装即可，支持线性扳机。

```{image} images/fpc/original-fpc.jpg
:alt: 原装排线，左右两侧为按键触点，中间为主板连接触点。
:width: 200px
```
````

````{container} fpc-option
**2. [ProShock 开源排线](https://oshwhub.com/helloworldztr/project_vedmiblb)**

打样请选择**第二版**，第一版的金手指方向有误。L2、R2 使用电阻分压或微动开关时，焊接两颗 10 kΩ（0603）电阻。使用 TMR 扳机时，这两颗电阻留空。

装好按键和扳机后，将排线插入主板背面的 **FPC2**，保留默认设置即可。

```{image} images/fpc/proshock-fpc.webp
:alt: 白色 ProShock 开源排线，中间印有 ProShock DS4 FPC。
:width: 200px
```
````

````{container} fpc-hml
**花明楼（HML）排线**需要补焊并调整设置。

1. 断电后，对照下方焊盘近照，**用焊锡连接红框内的独立焊盘和 10K 电阻的左端**。保留电阻。
2. 将排线插入主板背面的 **16 针 FPC2 插座**。
3. 连接[配置中心](https://dash.proshock.pro/)，进入「配置 → 系统」。在「设备设置」中将排线模式设为 **HML**，在「硬件方向」中开启 **L2 和 R2 反转**。点击「应用」，再点击「保存」，等待保存完成。

```{figure} images/fpc/hml-resistor-bridge.jpg
:alt: 红框内的独立焊盘在 10K 电阻左侧，需连接到电阻左端。
:width: 200px

补焊位置
```

```{figure} images/fpc/hml-overview.jpg
:alt: 花明楼 DS4 FPC AIO 排线，连接端位于下方中央。
:width: 200px

排线外观
```

```{figure} images/fpc/hml-settings.png
:alt: 配置中心的排线模式设为 HML，L2 和 R2 的反转均已开启。
:width: 200px

配置中心设置
```
````

````{container} fpc-option
**其他排线**

可使用转接板，将主板触点转为排线插座。

```{image} images/fpc/contact-adapter.jpg
:alt: 转接板安装在主板触点处，上方接出排线。
:width: 200px
```
````
