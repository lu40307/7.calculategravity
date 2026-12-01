# 地球物理作業 7：重力測站資料修正與重力異常解析

> **課程主題**：重力探勘與重力資料修正（Gravity Reductions & Gravity Anomalies）  
> **線上網頁**：啟用 GitHub Pages 後可透過 `index.html` 瀏覽簡潔版作業解析與互動驗算工具。

---

## 1. 題目內容（第 7 題）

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

## 2. 計算公式與答案總覽

> 採用國際重力公式 **IGF 1967**：
> $$g_t = 978{,}031.85\left(1 + 0.0053024\sin^2\phi - 0.0000058\sin^2 2\phi\right)\ \text{mGal}$$
> 標準地殼岩石密度 $\rho_r = 2.67\text{ g/cm}^3$，海水密度 $\rho_w = 1.03\text{ g/cm}^3$，布格常數 $2\pi G \approx 0.04193\text{ mGal}\cdot\text{cm}^3/(\text{g}\cdot\text{m})$。

### (a) 陸地測站（$h = 487.9\text{ m}$）

| 項目 | 符號 | 計算公式 | 計算結果 |
| :--- | :---: | :--- | :---: |
| **i) 理論重力** | $g_t$ | $g_t = 978{,}031.85(1 + 0.0053024\sin^2\phi - 0.0000058\sin^2 2\phi)$ | **`980,900.99 mGal`** |
| **ii) 自由空氣修正** | $\text{FAC}$ | $\text{FAC} = +0.3086\,h$ | **`+150.57 mGal`** |
| **iii) 布格修正** | $\text{BC}$ | $\text{BC} = -0.04193\,\rho_r\,h$（板塊效應量值 $54.62\text{ mGal}$） | **`-54.62 mGal`** |
| **iv) 自由空氣重力異常** | $\Delta g_{\text{FA}}$ | $\Delta g_{\text{FA}} = g_{\text{obs}} - g_t + \text{FAC}$ | **`-33.04 mGal`** |
| **v) 布格重力異常** | $\Delta g_{\text{BA}}$ | $\Delta g_{\text{BA}} = g_{\text{obs}} - g_t + \text{FAC} + \text{BC}$ | **`-87.66 mGal`** |

### (b) 海洋測站（海平面 $h = 0\text{ m}$，水深 $d = 487.9\text{ m}$）

| 項目 | 符號 | 計算公式 | 計算結果 |
| :--- | :---: | :--- | :---: |
| **海洋自由空氣異常** | $\Delta g_{\text{FA, ocean}}$ | $\Delta g_{\text{FA, ocean}} = g_{\text{obs}} - g_t + 0$ | **`-183.60 mGal`** |
| **海洋布格修正** | $\text{BC}_{\text{marine}}$ | $\text{BC}_{\text{marine}} = +0.04193(\rho_r - \rho_w)\,d$ | **`+33.55 mGal`** |
| **海洋布格重力異常** | $\Delta g_{\text{BA, ocean}}$ | $\Delta g_{\text{BA, ocean}} = \Delta g_{\text{FA, ocean}} + \text{BC}_{\text{marine}}$ | **`-150.05 mGal`** |

---

## 3. 核心物理原理

1. **理論重力 $g_t$**：因地球自轉離心力與扁率橢球幾何形狀，參考橢球面上的重力隨緯度 $\phi$ 增加而增大。
2. **自由空氣修正 $\text{FAC}$**：測站位於高程 $h$ 處，距離地心較海平面遠，重力隨高度遞減約 $0.3086\text{ mGal/m}$，歸算回海平面時須加上 $\text{FAC} = +0.3086\,h$。
3. **布格修正 $\text{BC}$**：
   - **陸地**：測站與海平面間存在密度 $\rho_r = 2.67\text{ g/cm}^3$、厚度 $h$ 的岩石板塊，產生額外向下引力，歸算時須扣除 $\text{BC} = -2\pi G\rho_r h \approx -0.04193\,\rho_r\,h$。
   - **海洋**：測站已於海平面（$h = 0\Rightarrow \text{FAC} = 0$），海面下水深 $d$ 由較輕的海水（$\rho_w = 1.03\text{ g/cm}^3$）取代岩石，故須將海水置換回岩石，加上密度差板塊的引力 $\text{BC}_{\text{marine}} = +0.04193(\rho_r - \rho_w)\,d$。

---

## 4. 檔案結構與使用方式

```text
.
├── index.html        # 互動式作業解答與原理網頁（可作為 GitHub Pages 首頁）
├── solve_gravity.py  # Python 數值計算與多參考重力公式驗證腳本
└── README.md         # 本說明文件
```

```bash
python solve_gravity.py
```
