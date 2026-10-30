# 南方科技大学 2022 年高等代数考研试题

## 1. 解下列线性方程组

$$
\begin{cases}
x_1+2x_2+3x_3+x_4+4x_5+x_6=1,\\
x_1+x_3+x_5=1,\\
2x_1+x_2+3x_3+x_4+x_5+2x_6=1,\\
x_1+x_2+2x_3+2x_5-x_6=2.
\end{cases}
$$

## 2. 矩阵乘积条件

$A,B$ 为 $n$ 阶方阵，假定
$$
ABAB=0,
$$
其中 $0$ 是 $n$ 阶零矩阵。

(1) 当 $n=1,2$ 时，证明 $BABA=0$。

(2) 当 $n>2$ 时，$BABA=0$ 是否成立？成立则证明，不成立则举反例。

## 3. 根子空间与诱导线性变换

$V$ 是 $n$ 维复线性空间，$\operatorname{End}(V)$ 是 $V$ 上所有线性变换全体构成的线性空间。$A$ 是 $\operatorname{End}(V)$ 上任意一个线性变换，可以诱导出另一线性变换
$$
\iota_A:\operatorname{End}(V)\longrightarrow\operatorname{End}(V),
\qquad B\longmapsto AB-BA.
$$
对 $\lambda\in\mathbb C$，$A$ 的 $\lambda$-根子空间定义为
$$
\{v\in V:(A-\lambda E)^m v=0,\ m\text{ 是某个正整数}\},
$$
其中 $E$ 是恒等映射。求证：$A$ 的根子空间皆是 $B$ 的不变子空间，当且仅当 $B$ 在 $\iota_A$ 的 $0$-根子空间里。

## 4. 行列式

设
$$
A=
\begin{pmatrix}
a+1&a+2&a+3&a+4&a+5\\
a+2&a+3&a+4&a+5&a+1\\
a+3&a+4&a+5&a+1&a+2\\
a+4&a+5&a+1&a+2&a+3\\
a+5&a+1&a+2&a+3&a+4
\end{pmatrix}.
$$

(1) 求矩阵 $A$ 的行列式；

(2) 当 $a$ 满足什么条件时，$A$ 可逆。

## 5. 线性泛函

设 $T$ 为 $M_{n\times n}(\mathbb C)$ 到 $\mathbb C$ 的线性映射，满足
$$
T(AB)=T(BA),\qquad \forall A,B\in M_{n\times n}(\mathbb C).
$$
问是否存在 $\lambda\in\mathbb C$，使得
$$
T(A)=\lambda\operatorname{tr}A,
$$
其中 $M_{n\times n}(\mathbb C)$ 为 $n$ 阶复矩阵全体，$\mathbb C$ 为复数域，$\operatorname{tr}$ 为矩阵的迹。

## 6. Jordan 标准形

设
$$
A=
\begin{pmatrix}
4&4&4\\
-2&3&6\\
1&3&6
\end{pmatrix}.
$$

(1) 求矩阵 $A$ 的若当标准形 $J$；

(2) 求可逆矩阵 $P$，使得 $P^{-1}AP=J$。

## 7. 实特征值

设 $A$ 为实对称矩阵，$B$ 为实对称正定矩阵。求证：$AB$ 的特征值为实数。

## 8. 分块矩阵的正定性

$A$ 为实对称正定矩阵，$\alpha$ 为非零实列向量。现由矩阵
$$
M=\begin{pmatrix}A&\alpha\\\alpha^{\mathsf T}&b\end{pmatrix}.
$$

(1) $b$ 满足什么条件时，$M$ 是正定矩阵？

(2) $b$ 满足什么条件时，$M$ 是半正定矩阵，且非正定？

(3) 当 $M$ 是半正定矩阵时，求解线性方程组 $Mx=0$。

## 9. 内积空间中的对偶基

$V$ 是一实内积空间，$e_1,\ldots,e_n$ 是它的基，且
$$
(e_i,e_j)\le0\qquad(i\ne j).
$$
$w_1,\ldots,w_n$ 也是它的基，且满足
$$
(e_i,w_j)=\delta_{ij}=
\begin{cases}
1,&i=j,\\
0,&i\ne j.
\end{cases}
$$
求证：
$$
(w_i,w_j)\ge0.
$$
