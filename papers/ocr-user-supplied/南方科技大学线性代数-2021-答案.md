# 南方科技大学 2021 年高等代数研究生入学考试题参考解答

## 一、秩为 1 的矩阵

设 $A$ 为 $m\times n$ 阶矩阵，且 $\operatorname{rank}(A)=1$。证明：

(1) $A=\alpha\beta^{\mathsf T}$，其中 $\alpha$ 为 $m$ 维向量，$\beta$ 为 $n$ 维向量。

(2) 若 $A$ 为方阵，则 $A^2=kA$，其中 $k=\operatorname{tr}(A)$。

(3) 若 $A$ 为方阵，且 $A^3=O$，则 $I-A$ 可逆，并求其逆。

### 证明

(1) 将矩阵 $A$ 化为列向量。不妨设
$$
A=(\alpha_1,\alpha_2,\ldots,\alpha_n).
$$
因为 $\operatorname{rank}(A)=1$，所以矩阵 $A$ 的行向量或列向量与其中某一行或一列成比例。不妨设
$$
A=(\alpha_1,l_1\alpha_1,\ldots,l_n\alpha_1)
=\alpha_1(1,l_1,\ldots,l_n),
$$
其中 $\alpha_1$ 为矩阵 $A$ 的第一列，$l_1,l_2,\ldots,l_n$ 为实数。记
$$
\beta^{\mathsf T}=(1,l_1,l_2,\ldots,l_n),
$$
则 $\alpha_1$ 为 $m$ 维向量，$\beta$ 为 $n$ 维向量，且 $A=\alpha_1\beta^{\mathsf T}$，结论得证。

(2) 由 (1) 可知
$$
A^2=(\alpha_1\beta^{\mathsf T})^2
=\alpha_1(\beta^{\mathsf T}\alpha_1)\beta^{\mathsf T}
=(\beta^{\mathsf T}\alpha_1)A.
$$
注意 $\beta^{\mathsf T}\alpha_1$ 是一个数。又由向量乘积和矩阵迹的定义，
$$
\operatorname{tr}(A)
=\operatorname{tr}(\alpha_1\beta^{\mathsf T})
=1\cdot a_{11}+l_1a_{21}+\cdots+l_na_{n1}
=\beta^{\mathsf T}\alpha_1.
$$
记 $k=\operatorname{tr}(A)$，则 $A^2=kA$，结论得证。

(3) 注意到
$$
(I-A)(I+A+A^2)=I+A+A^2-A-A^2-A^3=I-A^3=I.
$$
因此 $I-A$ 可逆，且其逆矩阵为
$$
(I-A)^{-1}=I+A+A^2.
$$

## 二、对称矩阵的判定

设矩阵 $A\in M_n(F)$。证明 $A$ 为对称阵的充要条件为
$$
AA^{\mathsf T}=A^2.
$$

### 证明

必要性：若 $A$ 为对称阵，则 $A=A^{\mathsf T}$，所以 $AA^{\mathsf T}=A^2$。

充分性：若 $AA^{\mathsf T}=A^2$，考虑
$$
\begin{aligned}
(A-A^{\mathsf T})(A-A^{\mathsf T})^{\mathsf T}
&=(A-A^{\mathsf T})(A^{\mathsf T}-A)\\
&=AA^{\mathsf T}-A^2-(A^{\mathsf T})^2+A^{\mathsf T}A.
\end{aligned}
$$
于是
$$
\operatorname{tr}\bigl((A-A^{\mathsf T})(A-A^{\mathsf T})^{\mathsf T}\bigr)
=\operatorname{tr}(A^{\mathsf T}A)-\operatorname{tr}((A^{\mathsf T})^2).
$$
又因为
$$
\begin{aligned}
\operatorname{tr}(A^{\mathsf T}A)-\operatorname{tr}((A^{\mathsf T})^2)
&=\operatorname{tr}(A^{\mathsf T}A)-\operatorname{tr}(((A^{\mathsf T})^2)^{\mathsf T})\\
&=\operatorname{tr}(A^{\mathsf T}A)-\operatorname{tr}(A^2)=0,
\end{aligned}
$$
可知若 $B=(b_{ij})=A-A^{\mathsf T}$，则
$$
0=\operatorname{tr}(BB^{\mathsf T})
=\sum_{i=1}^{n}(b_{i1}^2+b_{i2}^2+\cdots+b_{in}^2)\ge0.
$$
故 $b_{ij}=0$（$1\le i,j\le n$），即 $B=0$，从而 $A=A^{\mathsf T}$。结论得证。

## 三、构造齐次线性方程组

设 $\alpha_1,\alpha_2,\ldots,\alpha_m$ 是线性无关的 $n$ 维列向量。证明：必有 $n$ 元齐次线性方程组，使得 $\alpha_1,\alpha_2,\ldots,\alpha_m$ 为其基础解系。

### 证明

记 $A=(\alpha_1,\alpha_2,\ldots,\alpha_m)$。由于 $\alpha_1,\ldots,\alpha_m$ 线性无关，$\operatorname{rank}(A)=m$。相应齐次线性方程组的基础解系有 $n-m$ 个向量，记为 $\beta_1,\ldots,\beta_{n-m}$。

将这些向量与 $\alpha_1,\ldots,\alpha_m$ 合并，得到系数矩阵 $B$，使得
$$
B\begin{pmatrix}
\beta_1&\cdots&\beta_{n-m}&\alpha_1&\cdots&\alpha_m
\end{pmatrix}=0.
$$
由此可知 $\alpha_1,\ldots,\alpha_m$ 是以 $B$ 为系数矩阵的齐次线性方程组的解。由于 $\operatorname{rank}(B)=n-m$，该方程组基础解系有 $n-(n-m)=m$ 个向量；而 $\alpha_1,\ldots,\alpha_m$ 线性无关，恰好构成其基础解系。结论得证。

> 转写说明：原解答本段的矩阵记号与维数写法有几处不够清楚；这里按其论证意图整理了符号，结论与原文一致。

## 四、计算行列式

计算
$$
D_n=
\begin{vmatrix}
a_1+b_1&b_1&\cdots&b_1\\
b_2&a_2+b_2&\cdots&b_2\\
\vdots&\vdots&\ddots&\vdots\\
b_n&b_n&\cdots&a_n+b_n
\end{vmatrix}.
$$

### 解

由行列式性质可得
$$
\begin{aligned}
D_n
&=
\begin{vmatrix}
a_1&0&\cdots&0\\
0&a_2&\cdots&0\\
\vdots&\vdots&\ddots&\vdots\\
0&0&\cdots&a_n
\end{vmatrix}
+
\begin{vmatrix}
b_1&b_1&\cdots&b_1\\
b_2&b_2&\cdots&b_2\\
\vdots&\vdots&\ddots&\vdots\\
b_n&b_n&\cdots&b_n
\end{vmatrix}\\
&=\prod_{i=1}^{n}a_i+\sum_{i=1}^{n}b_i\prod_{\substack{j=1\\j\ne i}}^{n}a_j\\
&=\prod_{i=1}^{n}a_i\left(1+\sum_{j=1}^{n}\frac{b_j}{a_j}\right).
\end{aligned}
$$

## 五、秩的可加性

设 $A,B$ 为 $n$ 阶复方阵，且
$$
AB=BA=O,\qquad \operatorname{rank}(A^2)=\operatorname{rank}(A).
$$
证明：
$$
\operatorname{rank}(A+B)=\operatorname{rank}(A)+\operatorname{rank}(B).
$$

### 证明

利用维数公式
$$
\dim(\ker A+\ker B)
=\dim\ker A+\dim\ker B-\dim(\ker A\cap\ker B).
$$
只需验证
$$
\ker A+\ker B=\ker O,\qquad
\ker A\cap\ker B=\ker(A+B).
$$
由 $\operatorname{rank}(A)=\operatorname{rank}(A^2)$ 得到
$$
\ker A=\ker(A^2),\qquad \operatorname{Range}(A)=\operatorname{Range}(A^2).
$$
任取 $x\in\mathbb C^n$。因为 $Ax\in\operatorname{Range}(A)=\operatorname{Range}(A^2)$，存在 $y$ 使得 $Ax=A^2y$，于是
$$
x=Ay+(x-Ay).
$$
其中 $Ay\in\ker B$，且 $x-Ay\in\ker A$，从而 $\ker O\subseteq\ker A+\ker B$。反过来显然有 $\ker A+\ker B\subseteq\ker O$，所以
$$
\ker A+\ker B=\ker O.
$$
若 $x\in\ker(A+B)$，则 $A^2x=A(A+B)x=0$，故 $x\in\ker(A^2)=\ker A$；进一步 $x\in\ker B$。反过来 $\ker A\cap\ker B\subseteq\ker(A+B)$ 显然成立，因此
$$
\ker A\cap\ker B=\ker(A+B).
$$
由维数公式可知
$$
\operatorname{rank}(A+B)=\operatorname{rank}(A)+\operatorname{rank}(B),
$$
结论得证。

## 六、Jordan 标准形

解答中给出的矩阵为
$$
A=
\begin{pmatrix}
-3&0&8\\
3&-1&8\\
2&0&-6
\end{pmatrix},
$$
求 $P$，使得 $P^{-1}AP=J$。

### 解

矩阵特征多项式为
$$
|\lambda I-A|=(\lambda+1)^2(\lambda+2).
$$
又因为
$$
\operatorname{rank}(-I-A)
=\operatorname{rank}
\begin{pmatrix}
2&0&-8\\
-3&0&-8\\
-2&0&5
\end{pmatrix}
=2,
$$
所以对角元为 $-1$ 的约当块有 $3-\operatorname{rank}(-I-A)=1$ 个；对角元为 $-2$ 的约当块只有一个。因此初等因子为
$$
x+1,\qquad (x+1)^2,\qquad x+2.
$$
故约当标准形为
$$
J=\operatorname{diag}\left(
\begin{pmatrix}-1&1\\0&-1\end{pmatrix},-2
\right).
$$
设 $P=(p_1,p_2,p_3)$，则
$$
AP=A(p_1,p_2,p_3)=(p_1,p_2,p_3)J,
$$
化解可得
$$
Ap_1=-p_1,\qquad Ap_2=p_1-p_2,\qquad Ap_3=-2p_3.
$$
可知 $p_1,p_3$ 分别是矩阵 $A$ 的以 $-1,-2$ 为特征值的特征向量。解方程组
$$
(A+I)x=0,\qquad (A+2I)x=0
$$
可得 $p'_1=(\, ,\, ,\, )^{\mathsf T}$、$p'_3=(\, ,\, ,\, )^{\mathsf T}$。
又因为 $Ap_2=p_1-p_2$，可知 $(A+2I)p_2=p_1$，即 $p_2$ 是 $(A+2I)x=p_1$ 的解。解得 $p'_2=(\, ,\, ,\, )^{\mathsf T}$。

因此存在由上述向量构成的矩阵 $P=(p_1,p_2,p_3)$，使得 $P^{-1}AP=J$。

> 原 PDF 注明“此题有误”；特征向量与广义特征向量的坐标在原件中留空。此外，本解答中使用的矩阵与试卷页上所印矩阵有符号差异，均按原件分别保留。

## 七、子空间和为直和的充要条件

设 $V_1,V_2,\ldots,V_s$ 是有限维线性空间 $V$ 上的 $s$ 个子空间。证明：$V_1+V_2+\cdots+V_s$ 是直和的充要条件为
$$
\dim(V_1+V_2+\cdots+V_s)=\dim V_1+\dim V_2+\cdots+\dim V_s.
$$

### 证明

必要性：若 $V_1+V_2+\cdots+V_s$ 是直和，则
$$
V_i\cap\left(\sum_{j\ne i}V_j\right)=\{0\},\qquad i=1,2,\ldots,s.
$$
于是
$$
\dim\left(\sum_{i=1}^{s}V_i\right)
=\dim\left(V_1+\sum_{i=2}^{s}V_i\right)
=\dim V_1+\dim\left(\sum_{i=2}^{s}V_i\right).
$$
注意 $V_2\cap(V_3+\cdots+V_s)\subseteq V_2\cap(V_1+V_3+\cdots+V_s)=\{0\}$。因此对 $s$ 作数学归纳法可得
$$
\dim\left(\sum_{i=2}^{s}V_i\right)=\sum_{i=2}^{s}\dim V_i,
$$
进而
$$
\dim\left(\sum_{i=1}^{s}V_i\right)=\sum_{i=1}^{s}\dim V_i.
$$

充分性：设
$$
\dim(V_1+V_2+\cdots+V_s)=\dim V_1+\dim V_2+\cdots+\dim V_s.
$$
在 $V_i$ 中取一组基 $\alpha_{i1},\ldots,\alpha_{im_i}$，其中 $m_i=\dim V_i$。则
$$
\sum_{i=1}^{s}V_i
=\langle\alpha_{11},\ldots,\alpha_{1m_1}\rangle+\cdots+
\langle\alpha_{s1},\ldots,\alpha_{sm_s}\rangle
=\langle\alpha_{11},\ldots,\alpha_{1m_1},\ldots,\alpha_{s1},\ldots,\alpha_{sm_s}\rangle.
$$
由已知条件，
$$
\dim\left(\sum_{i=1}^{s}V_i\right)=\sum_{i=1}^{s}\dim V_i
=\sum_{i=1}^{s}m_i,
$$
故这些基向量线性无关，构成 $\sum_{i=1}^{s}V_i$ 的一组基。在 $\sum_{i=1}^{s}V_i$ 中，若
$$
0=\alpha_1+\alpha_2+\cdots+\alpha_s,\qquad \alpha_i\in V_i,
$$
将各 $\alpha_i$ 用对应基表示，由上述基向量的线性无关性可推出 $\alpha_i=0$（$i=1,2,\ldots,s$）。这证明了表示法唯一，从而 $\sum_{i=1}^{s}V_i$ 是直和。

## 八、球面上的不动点

设 $n$ 条直线 $l_1,l_2,\ldots,l_n$ 过球面
$$
S^3=\{(x,y,z)\mid x^2+y^2+z^2=1\}
$$
的球心，以 $l_k$（$1\le k\le n$）为轴旋转 $S^3$。证明：$n$ 次旋转后，球上有一个不动点。

### 证明

考虑欧几里得空间上的旋转变换 $\varphi_k$（$k=1,2,\ldots,n$），对应于 $l_k$ 为轴的旋转。每个旋转变换 $\varphi_k$ 对应的表示矩阵 $A_k$（$k=1,2,\ldots,n$）行列式为 $1$，且每个旋转变换是正交变换。记
$$
\varphi=\varphi_1\varphi_2\cdots\varphi_n.
$$
因为
$$
\varphi\varphi'
=(\varphi_1\varphi_2\cdots\varphi_n)
(\varphi_1\varphi_2\cdots\varphi_n)'
=\varphi_1\varphi_2\cdots\varphi_n\varphi_n'\cdots\varphi_2'\varphi_1'
=I,
$$
所以 $\varphi$ 是一个旋转变换，其表示矩阵 $A$ 的行列式为 $1$。又由 $A$ 为正交矩阵可知存在矩阵 $Q$，使得
$$
Q^{\mathsf T}AQ=
\begin{pmatrix}
1&0&0\\
0&\cos\theta&-\sin\theta\\
0&\sin\theta&\cos\theta
\end{pmatrix}.
$$
因此 $1$ 是 $A$ 的一个特征值。

假设存在一个不动点 $X_0=(x_0,y_0,z_0)$，即说明点 $X_0$ 在复合旋转下仍是点 $X_0$，即 $\varphi X_0=X_0$。对应坐标表示不变，也就是
$$
AX=x.
$$
所以存在不动点等价于矩阵 $A$ 存在特征值 $1$，结论得证。
