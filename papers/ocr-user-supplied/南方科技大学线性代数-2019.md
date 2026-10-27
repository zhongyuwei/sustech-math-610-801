# 南方科技大学 2019 年高等代数考研试题

## 1. 求线性方程组的通解

设
$$
A=(\alpha_1,\ldots,\alpha_n),\qquad
\alpha_n=\alpha_1+\cdots+\alpha_{n-1},\qquad
\operatorname{rank}A=n-1.
$$
若
$$
\beta=\alpha_1+\cdots+\alpha_{n-1}+\alpha_n,
$$
求 $Ax=\beta$ 的通解。

## 2. 证明秩相等

设 $A$ 是 $m\times n$ 矩阵。证明：
$$
\operatorname{rank}A=\operatorname{rank}(A^{\mathsf T}A).
$$

## 3. 线性方程组有解的充要条件

证明：线性方程组
$$
\begin{cases}
a_{11}x_1+a_{12}x_2+\cdots+a_{1n}x_n=b_1,\\
a_{21}x_1+a_{22}x_2+\cdots+a_{2n}x_n=b_2,\\
\hspace{3em}\vdots\\
a_{n1}x_1+a_{n2}x_2+\cdots+a_{nn}x_n=b_n
\end{cases}
$$
对任何 $b_1,b_2,\ldots,b_n$ 都有解的充要条件是系数行列式
$$
|a_{ij}|\ne0.
$$

## 4. 行列式与逆矩阵

设
$$
A=
\begin{pmatrix}
x_1y_1+1&x_1y_2&x_1y_3&x_1y_4&x_1y_5\\
x_2y_1&x_2y_2+1&x_2y_3&x_2y_4&x_2y_5\\
x_3y_1&x_3y_2&x_3y_3+1&x_3y_4&x_3y_5\\
x_4y_1&x_4y_2&x_4y_3&x_4y_4+1&x_4y_5\\
x_5y_1&x_5y_2&x_5y_3&x_5y_4&x_5y_5+1
\end{pmatrix}.
$$

(1) 求 $|A|$。

(2) 当满足什么条件时，$A$ 可逆？在此条件下求 $A$ 的逆矩阵。

## 5. 特征值与 Jordan 标准形

设
$$
A=
\begin{pmatrix}
1&-3&3\\
-2&-6&13\\
-1&-4&8
\end{pmatrix}.
$$

(1) 求 $A$ 的特征多项式及特征值；

(2) 求特征子空间的基；

(3) 求 $A$ 的 Jordan 标准形 $J$；

(4) 求可逆矩阵 $P$，使得 $P^{-1}AP=J$。

## 6. 正定性

设 $H$ 正定。对任意满足 $y^{\mathsf T}z>0$ 的 $y,z\in\mathbb R^n$，证明：
$$
\widehat H
=H-\frac{Hyy^{\mathsf T}H}{y^{\mathsf T}Hy}
+\frac{zz^{\mathsf T}}{y^{\mathsf T}z}
$$
正定。

## 7. 二次型与子空间

设 $Q(x)$ 为实二次型，
$$
V=\{x\in\mathbb R^n:Q(x)=0\}.
$$
证明：$V$ 是 $\mathbb R^n$ 的子空间，当且仅当 $Q(x)$ 半正定或半负定。

## 8. 正定分块矩阵

设
$$
H=\begin{pmatrix}A&B\\B^{\mathsf T}&C\end{pmatrix}
$$
正定，其中 $A_{n\times n}$、$B_{n\times m}$、$C_{m\times m}$。证明：

(1)
$$
|H|\le |A|\cdot|C|,
$$
当且仅当 $B=0$ 时等号成立；

(2) 对任意 $R_{n\times m}$，
$$
\frac{|H|}{|A|}
\le
|C+R^{\mathsf T}B+R^{\mathsf T}AR+B^{\mathsf T}R|,
$$
当且仅当 $AR+B=0$ 时等号成立。

## 9. 维数公式

设 $A$ 是有限维线性空间 $V$ 的线性变换，$U$ 是 $V$ 的子空间。证明：
$$
\dim A(U)+\dim\bigl(A^{-1}(0)\cap U\bigr)=\dim U.
$$

## 10. 极分解

设 $A$ 是非奇异实方阵，则存在正交矩阵 $T$ 和正定矩阵 $U$，使得
$$
A=TU.
$$
