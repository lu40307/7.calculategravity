# 地球物理作業 8-2：重力測站資料修正與重力異常解析

> **課程主題**：重力探勘與重力資料修正（Gravity Reductions & Gravity Anomalies）  
> **題目來源**：Robert J. Lillie, *Whole Earth Geophysics*, Chapter 8, Problem 8-2  
> **線上網頁**：啟用 GitHub Pages 後可透過 `index.html` 瀏覽互動式解析與原理圖解。

---

## 1. 題目內容（Problem 8-2）

已知某重力測站觀測資料如下：
- **緯度（Latitude, $\phi$）**：$48.1195^\circ\text{ N}$
- **經度（Longitude, $\lambda$）**：$12.1878^\circ\text{ E}$
- **高程（Elevation, $h$）**：$487.9\text{ m}$
- **觀測重力（Observed gravity, $g_{\text{obs}}$）**：$980,717.39\text{ mGal}$

**a)** 計算以下各項數值：
- **i)** 理論重力（theoretical gravity, $g_t$）
- **ii)** 自由空氣修正（free-air correction, $\text{FAC}$）
- **iii)** 布格修正（Bouguer correction, $\text{BC}$）
- **iv)** 自由空氣重力異常（free-air gravity anomaly, $\Delta g_{\text{FA}}$）
- **v)** 布格重力異常（Bouguer gravity anomaly, $\Delta g_{\text{BA}}$）

**b)** 假設題 (a) 中的重力測站具有完全相同的緯度、經度與觀測重力，但測站位於海平面上（$h = 0\text{ m}$），其下方海水深度為 $d = 487.9\text{ m}$。請重新計算**自由空氣重力異常**與**布格重力異常**。

---

## 2. 作業答案總覽

> 採用國際重力公式 **IGF 1967**（Lillie 課本形式：$g_t = 978,031.85\left(1 + 0.0053024\sin^2\phi - 0.0000058\sin^2 2\phi\right)\text{ mGal}$），標準地殼岩石密度 $\rho_r = 2.67\text{ g/cm}^3$，海水密度 $\rho_w = 1.03\text{ g/cm}^3$，布格常數 $2\pi G \approx 0.04193\text{ mGal}\cdot\text{cm}^3/(\text{g}\cdot\text{m})$。  
> *(網頁與 `solve_gravity.py` 亦提供 IGF 1967 $\sin^4\phi$ 形式及 GRS 1980 基準之對照結果。)*

### (a) 陸地測站（$h = 487.9\text{ m}$）

| 項目 | 符號 | 計算公式 | 計算結果 |
| :--- | :---: | :--- | :---: |
| **i) 理論重力** | $g_t$ | $978,031.85(1 + 0.0053024\sin^2\phi - 0.0000058\sin^2 2\phi)$ | **`980,900.99 mGal`** |
| **ii) 自由空氣修正** | $\text{FAC}$ | $+0.3086 \times h$ | **`+150.57 mGal`** |
| **iii) 布格修正** | $\text{BC}$ | $-0.04193 \times \rho_r \times h$（板塊重力效應為 $54.62\text{ mGal}$） | **`-54.62 mGal`** |
| **iv) 自由空氣重力異常** | $\Delta g_{\text{FA}}$ | $g_{\text{obs}} - g_t + \text{FAC}$ | **`-33.04 mGal`** |
| **v) 布格重力異常** | $\Delta g_{\text{BA}}$ | $g_{\text{obs}} - g_t + \text{FAC} + \text{BC}$ | **`-87.66 mGal`** |

### (b) 海洋測站（海平面 $h = 0\text{ m}$，水深 $d = 487.9\text{ m}$）

| 項目 | 符號 | 計算公式 | 計算結果 |
| :--- | :---: | :--- | :---: |
| **自由空氣修正** | $\text{FAC}$ | $0.3086 \times 0$（測站已位於海平面） | **`0.00 mGal`** |
| **海洋自由空氣異常** | $\Delta g_{\text{FA, ocean}}$ | $g_{\text{obs}} - g_t + 0$ | **`-183.60 mGal`** |
| **海洋布格修正** | $\text{BC}_{\text{marine}}$ | $+0.04193 \times (\rho_r - \rho_w) \times d$ | **`+33.55 mGal`** |
| **海洋布格重力異常** | $\Delta g_{\text{BA, ocean}}$ | $\Delta g_{\text{FA, ocean}} + \text{BC}_{\text{marine}}$ | **`-150.05 mGal`** |

---

## 3. 核心物理原理解說

1. **緯度修正／理論重力（Theoretical Gravity, $g_t$）**  
   地球因自轉產生離心力（赤道最大、兩極為零）且呈現赤道略鼓、兩極略扁的旋轉橢球體（oblate spheroid），使重力加速度隨緯度增加而增大。$g_t$ 代表參考橢球面（平均海平面）上隨緯度變化的理想重力值。

2. **自由空氣修正（Free-Air Correction, $\text{FAC}$）**  
   測站位於高程 $h$ 處，距離地心較海平面更遠，因此重力隨高度遞減，垂直重力梯度約 $-0.3086\text{ mGal/m}$。將觀測值歸算回海平面時，須加上 $\text{FAC} = +0.3086\,h$；此時僅考慮距離變化而忽略測站與海平面之間的岩石質量，故稱為「自由空氣」。

3. **布格修正（Bouguer Correction, $\text{BC}$）**  
   - **陸地測站**：測站與海平面之間實際上存在厚度為 $h$、密度為 $\rho_r$ 的岩石層。此水平無限平板會對測站產生額外向下的引力 $2\pi G \rho_r h \approx 0.04193 \rho_r h$，歸算至海平面時須將此多餘質量引力**減去**（$\text{BC} = -0.04193 \rho_r h$）。
   - **海洋測站**：測站已位於海平面（$h = 0$，故 $\text{FAC} = 0$），但海面下深度 $d$ 的空間是由低密度海水（$\rho_w = 1.03\text{ g/cm}^3$）取代標準地殼岩石（$\rho_r = 2.67\text{ g/cm}^3$），形成質量虧損。海洋布格修正將海水層置換為標準岩石，因此須**加上**密度差板塊的引力：$\text{BC}_{\text{marine}} = +0.04193(\rho_r - \rho_w)d$。

4. **地質背景補充**  
   本題座標 $(48.1195^\circ\text{ N},\ 12.1878^\circ\text{ E})$ 實際位於德國南部巴伐利亞阿爾卑斯山前緣盆地（Alpine Foreland / Molasse Basin）。陸地布格重力異常約 $-87.66\text{ mGal}$ 的顯著負異常，正反映了阿爾卑斯造山帶深部較厚的低密度地殼山根（crustal root）與前陸盆地沉積物之均衡補償效應（Airy isostasy）。

---

## 4. 檔案結構與使用方式

```text
.
├── index.html        # 互動式作業解答與原理視覺化網頁（可直接作為 GitHub Pages 首頁）
├── solve_gravity.py  # Python 數值計算與多參考重力公式驗證腳本
└── README.md         # 本說明文件
```

### 本地驗證計算
```bash
python solve_gravity.py
```

### 瀏覽網頁
直接於瀏覽器開啟 `index.html`，或於 GitHub Repository 的 **Settings → Pages** 中選擇從 `main` 分支根目錄部署，即可透過 GitHub Pages 線上瀏覽完整作業解析與互動計算機。
