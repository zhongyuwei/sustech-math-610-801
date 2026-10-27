# 南方科技大学 2023 年高等代数

## 1. 线性方程组

$$
\begin{cases}
x_1+4x_2+2x_3+3x_4=b,\\
3x_1+12x_2+6x_3+8x_4=9,\\
2x_1+8x_2+4x_3+8x_4=12.
\end{cases}
$$

(1) $b$ 为何值时，方程组有解？

(2) 有解时求一般解。

## 2. 矩阵多项式

$A$ 为 $n$ 阶实矩阵，且
$$
A^3=2A+4E,
$$
求所有满足条件的 $A$。

## 3. 分块矩阵的特征值

$B$ 是 $n$ 阶可逆实方阵，
$$
A=\begin{pmatrix}E&B\\B^{\mathsf T}&0\end{pmatrix},
$$
求 $A$ 的正、负、零特征值个数。

## 4. 矩阵平方根

若复方阵 $A,B$ 满足 $B^2=A$，则称 $B$ 是 $A$ 的一个平方根。

(1) 举一个 $2$ 阶复方阵无平方根的例子；

(2) 证明：所有二阶可逆复方阵一定有平方根；

(2) $n$ 阶（$n\ge3$）可逆复方阵是否一定有平方根？说明理由。

> 原 PDF 的第三小题编号也写成“(2)”，此处按原件保留。

## 5. 线性映射的维数

$$
W=\mathbb R^{n\times2}
$$
是由 $n\times2$ 实矩阵生成的线性空间。映射 $T:W\to W$，
$$
T(X)=AX,
$$
其中 $A$ 是秩为 $r$ 的 $n$ 阶实方阵。

(1) 验证 $T$ 为线性映射；

(2) 求 $\dim\ker T,\dim\operatorname{Im}T$。

## 6. 证明矩阵可交换

$A,B$ 是 $n$ 阶复方阵，满足
$$
A+B=AB,
$$
求证 $AB=BA$。

## 7. 集合交矩阵的行列式

$E_1,E_2,\ldots,E_{2^n-1}$ 是 $\{1,2,\ldots,2^n-1\}$ 的一个非空子集的排序。矩阵
$$
A_{(2^n-1)\times(2^n-1)}
$$
中元素
$$
a_{ij}=
\begin{cases}
0,&E_i\cap E_j=\varnothing,\\
1,&E_i\cap E_j\ne\varnothing.
\end{cases}
$$
求
$$
\det A_{(2^n-1)\times(2^n-1)}.
$$

## 8. 可逆矩阵子空间

设 $\Sigma$ 是 $n$ 阶实方阵构成的线性空间，$U$ 是 $\Sigma$ 的子空间，且 $U$ 中所有非零元素都是可逆矩阵。令
$$
\varphi(n)=\max_{U\subseteq\Sigma}\dim U.
$$

(1) $n$ 为奇数时，$\varphi(n)=1$；

(2) $n$ 为偶数时，$\varphi(n)\le n$。

## 9. 两两内积为负的向量组

$(V,(\cdot,\cdot))$ 是 $n$ 维实内积空间，向量组
$$
S=\{\alpha_1,\ldots,\alpha_k\}\subset V,
$$
且
$$
(\alpha_i,\alpha_j)<0\qquad(1\le i\ne j\le n).
$$
求证：
$$
k\le n+1.
$$
