# 地球物理作業 7：重力測站資料修正與重力異常解析

> **線上網頁**：在瀏覽器開啟 `index.html`（或透過 GitHub Pages）即可查看完整圖解、算式與互動驗算工具。

---

## 1. 題目原文與說明

**7.** Given the following data for a gravity station:
- Latitude: $48.1195^\circ\text{ N}$
- Longitude: $12.1878^\circ\text{ E}$
- Elevation: $487.9\text{ m}$
- Observed gravity: $980,717.39\text{ mGal}$

**a)** Calculate the: **i)** theoretical gravity; **ii)** free air correction; **iii)** Bouguer correction; **iv)** free air gravity anomaly; and **v)** Bouguer gravity anomaly.  
**b)** Suppose that the gravity station in (a) had exactly the same latitude, longitude and observed gravity, but it was located on the surface of the ocean, over a water depth of $487.9\text{ m}$. Recompute the free-air and Bouguer gravity anomalies.

**白話翻譯**：  
已知某個重力測站的經緯度、海拔高度（$487.9\text{ m}$）與實際量到的重力值（$980,717.39\text{ mGal}$）：
- **題 (a)**：測站在陸地上，請依序算出：i) 理論重力、ii) 自由空氣修正、iii) 布格修正、iv) 自由空氣重力異常、v) 布格重力異常。
- **題 (b)**：如果緯度、經度、實際量到的重力都不變，但測站改放在「海平面上」，底下海水深度是 $487.9\text{ m}$，請重新算出「自由空氣重力異常」和「布格重力異常」。

---

## 2. 為什麼要這樣做？（白話觀念）

我們想用重力儀找出「地底下哪裡有特別重或特別輕的物質」，但直接量到的重力會受到**緯度、高度、腳下岩層／海水**的影響。因此要先扣掉這些已知影響，才能看出真正的地下異常：

1. **理論重力（Theoretical Gravity, $g_t$）**  
   地球會自轉且不是正圓球（赤道微凸、兩極微扁），不同緯度原本的重力就不一樣。「理論重力」就是這條緯度的**理想標準值（算在海平面上）**，用來當比較的基準線。
2. **自由空氣修正（Free-Air Correction, $\text{FAC}$）**  
   測站在高處時離地心較遠，重力會變弱（每升高 $1\text{ m}$ 約少 $0.3086\text{ mGal}$）。為了把山上量到的數值「搬回海平面」和理論重力比較，必須把因高度變弱的重力**加回來**。這一步只算高度距離，先不管腳下踩著什麼。
3. **布格修正（Bouguer Correction, $\text{BC}$）**  
   - **陸地**：測站與海平面之間其實塞滿了岩石（平均密度 $\rho_r = 2.67\text{ g/cm}^3$）。這層岩石會多出額外引力，使讀數偏大，所以要把它**扣掉**（負號）。
   - **海洋**：海平面底下本來該是岩石的地方現在裝了比較輕的海水（$\rho_w = 1.03\text{ g/cm}^3$），質量比較少。為了和標準岩石比較，要把這層海水想像成「換回岩石」，補回密度差 $(\rho_r - \rho_w)$ 造成的引力，所以是**加上去**（正號）。
4. **重力異常（Gravity Anomaly）**  
   將實際測到的重力修正回海平面後，減掉「理論重力基準值」，剩下的差值就是異常。負值表示測站下方整體質量比標準模型輕，正值表示比較重。

---

## 3. 解題步驟與答案總覽

> 採用公式：**IGF 1967** 理論重力式，岩石密度 $\rho_r = 2.67\text{ g/cm}^3$，海水密度 $\rho_w = 1.03\text{ g/cm}^3$，布格係數 $0.04193$。

### (a) 陸地測站（高度 $h = 487.9\text{ m}$）

1. **i) 理論重力**：代入緯度 $\phi = 48.1195^\circ$
   $$g_t = 978{,}031.85\left(1 + 0.0053024\sin^2\phi - 0.0000058\sin^2 2\phi\right) \approx \mathbf{980{,}900.99\ \mathrm{mGal}}$$
2. **ii) 自由空氣修正**：因高度 $487.9\text{ m}$ 損失的重力，須加回
   $$\mathrm{FAC} = +0.3086 \times 487.9 \approx \mathbf{+150.57\ \mathrm{mGal}}$$
3. **iii) 布格修正**：扣掉腳下 $487.9\text{ m}$ 厚岩石板塊的引力
   $$\mathrm{BC} = -0.04193 \times 2.67 \times 487.9 \approx \mathbf{-54.62\ \mathrm{mGal}}$$
4. **iv) 自由空氣重力異常**：觀測值減理論值，再加上高度修正
   $$\Delta g_{\mathrm{FA}} = 980{,}717.39 - 980{,}900.99 + 150.57 \approx \mathbf{-33.04\ \mathrm{mGal}}$$
5. **v) 布格重力異常**：自由空氣異常再扣掉岩石板塊引力
   $$\Delta g_{\mathrm{BA}} = -33.04 - 54.62 \approx \mathbf{-87.66\ \mathrm{mGal}}$$

### (b) 海洋測站（海平面 $h = 0\text{ m}$，水深 $d = 487.9\text{ m}$）

1. **海洋自由空氣重力異常**：測站就在海平面（$h = 0\text{ m}$），所以自由空氣修正為 $0$
   $$\Delta g_{\mathrm{FA,\,ocean}} = 980{,}717.39 - 980{,}900.99 + 0 \approx \mathbf{-183.60\ \mathrm{mGal}}$$
2. **海洋布格修正**：把 $487.9\text{ m}$ 深的海水換回岩石，補上密度差 $(2.67 - 1.03 = 1.64\text{ g/cm}^3)$ 的引力
   $$\mathrm{BC}_{\mathrm{marine}} = +0.04193 \times (2.67 - 1.03) \times 487.9 \approx \mathbf{+33.55\ \mathrm{mGal}}$$
3. **海洋布格重力異常**：
   $$\Delta g_{\mathrm{BA,\,ocean}} = -183.60 + 33.55 \approx \mathbf{-150.05\ \mathrm{mGal}}$$

---

## 4. 檔案結構

- `index.html`：簡潔版題目、白話原理圖解、算式與互動驗算網頁
- `solve_gravity.py`：Python 驗算腳本（執行 `python solve_gravity.py`）
- `README.md`：本說明文件
