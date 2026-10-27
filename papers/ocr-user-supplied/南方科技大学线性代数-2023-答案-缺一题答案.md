# 2023 南方科技大学高等代数：试题与参考解答

> 转写说明：本 PDF 包含试题和解答。第 7 题解答处原文写“暂未解决，题目有误”；试题中的题号重复、题面版本差异以及解答中的空缺均按原件保留。

## 试题

### 1. 线性方程组

$$
\begin{cases}
x_1+4x_2+2x_3+3x_4=b,\\
3x_1+12x_2+6x_3+8x_4=9,\\
2x_1+8x_2+4x_3+8x_4=12.
\end{cases}
$$

(1) $b$ 为何值，方程组有解；

(2) 有解时求一般解。

### 2. 矩阵多项式

$A$ 为 $n$ 阶实矩阵，且 $A^3=2A+4E$，求所有满足条件的 $A$。

### 3. 分块矩阵的特征值

$B$ 是 $n$ 阶可逆实方阵，
$$
A=\begin{pmatrix}E&B\\B^{\mathsf T}&0\end{pmatrix},
$$
求 $A$ 的正、负、零特征值个数。

### 4. 矩阵平方根

若复方阵 $A,B$ 满足 $B^2=A$，则称 $B$ 是 $A$ 的一个平方根。

(1) 举一个 $2$ 阶复方阵无平方根的例子；

(2) 证明：所有二阶可逆复方阵一定有平方根；

(2) $n$ 阶（$n\ge3$）可逆复方阵是否一定有平方根？说明理由。

### 5. 线性映射的维数

$W=\mathbb R^{n\times2}$ 是 $n\times2$ 实矩阵生成的线性空间，映射 $T:W\to W$，$T(X)=AX$，其中 $A$ 是秩为 $r$ 的 $n$ 阶实方阵。

(1) 验证 $T$ 为线性映射；

(2) 求 $\dim\ker T,\dim\operatorname{Im}T$。

### 6. 证明矩阵可交换

$A,B$ 是 $n$ 阶复方阵，满足 $A+B=AB$，求证 $AB=BA$。

### 7. 集合交矩阵的行列式

$E_1,\ldots,E_n$ 是 $\{1,2,\ldots,n\}$ 的一个非空子集的排序，矩阵 $A_n$ 中元素
$$
a_{ij}=
\begin{cases}
0,&E_i\cap E_j=\varnothing,\\
1,&E_i\cap E_j\ne\varnothing.
\end{cases}
$$
求 $\det A_n$。

### 8. 可逆矩阵子空间

设 $\Sigma$ 是 $n$ 阶复方阵构成的线性空间，$U$ 是 $\Sigma$ 的子空间，且 $U$ 中所有非零元素都是可逆矩阵。令
$$
\varphi(n)=\max_{U\subseteq\Sigma}\dim U.
$$

(1) $n$ 为奇数时，$\varphi(n)=1$；

(2) $n$ 为偶数时，$\varphi(n)\le n-1$。

### 9. 两两内积为负的向量组

$(V,(\cdot,\cdot))$ 是 $n$ 维实内积空间，向量组 $S=\{\alpha_1,\ldots,\alpha_k\}\subset V$，且
$$
(\alpha_i,\alpha_j)<0\qquad(1\le i\ne j\le n).
$$
求证：$k\le n+1$。

## 解答

### 1. 线性方程组

增广矩阵经过初等行变换：
$$
\begin{pmatrix}
1&4&2&3&b\\
3&12&6&8&9\\
2&8&4&8&12
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1&4&2&3&b\\
0&0&0&-1&9-3b\\
0&0&0&2&12-2b
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1&4&2&3&b\\
0&0&0&1&3b-9\\
0&0&0&0&30-8b
\end{pmatrix}.
$$
方程组有解，则
$$
b=\frac{15}{4}.
$$
特解为
$$
\alpha=
\begin{pmatrix}
-1\\0\\-1\\ \frac94
\end{pmatrix},
$$
导出解为
$$
\beta=
\begin{pmatrix}
2\\0\\0\\-1
\end{pmatrix},
\qquad
\gamma=
\begin{pmatrix}
4\\-1\\0\\0
\end{pmatrix}.
$$
方程组的一般解为
$$
\alpha+u\beta+v\gamma,\qquad u,v\in\mathbb F.
$$

### 2. 矩阵多项式

$$
x^3-2x-4=(x-2)(x^2+2x+2)
$$
是 $A$ 的零化多项式，所以 $A$ 的最小多项式可能为
$$
x-2,\qquad x^2+2x+2,\qquad (x-2)(x^2+2x+2).
$$

当最小多项式为 $x-2$ 时，$A=2E$。

当最小多项式为 $x^2+2x+2$ 时，$A$ 的有理标准型由若干个如下二阶块组成：
$$
C=
\begin{pmatrix}
0&-2\\
1&-2
\end{pmatrix}.
$$
因此 $A$ 与由这些块组成的分块对角矩阵相似。

当最小多项式为 $(x-2)(x^2+2x+2)$ 时，$A$ 的有理标准型由特征值 $2$ 的一阶块及上述二阶块组成，因此 $A$ 与相应分块对角矩阵相似。

### 3. 分块矩阵的特征值个数

$$
|xE-A|
=\left|(x^2-x)E_n-B^{\mathsf T}B\right|.
$$
由于 $B^{\mathsf T}B$ 是正定矩阵，方程
$$
x(x-1)=t,\qquad t>0
$$
有一正一负两个实根。因此 $A$ 有 $n$ 个正特征值、$n$ 个负特征值和 $0$ 个零特征值。

原 PDF 另以红字附注：若 $A,B,C,D$ 为方阵且 $AC=CA$，则
$$
\begin{vmatrix}A&B\\C&D\end{vmatrix}=|AD-CB|.
$$

### 4. 矩阵平方根

此题本质如下：证明
$$
X^k=J_n(a),\qquad X\in\mathbb C^{n\times n},\quad n,k\ge2
$$
在 $a\ne0$ 时有解，在 $a=0$ 时无解。

当 $a\ne0$ 时，由二项式展开，令 $x=J_n(a^{1/k})$、$x_0=a^{1/k}E$，可得
$$
J_n(a^{1/k})^k=
\begin{pmatrix}
a&*&\cdots&*\\
0&a&\cdots&*\\
\vdots&\vdots&\ddots&\vdots\\
0&0&\cdots&a
\end{pmatrix},
$$
其中星号处不为 $0$。显然该矩阵相似于 $J_n(a)$，故存在可逆矩阵 $P$ 使得
$$
PJ_n(a^{1/k})^kP^{-1}=J_n(a).
$$
令 $X=PJ_n(a^{1/k})P^{-1}$，则 $X^k=J_n(a)$。

当 $a=0$ 时，若有解 $X$，则 $X$ 的特征值均为 $0$。由于
$$
n-1=\operatorname{rank}J_n(0)=\operatorname{rank}X^k\le \operatorname{rank}X,
$$
而 $\operatorname{rank}X<n$，所以 $\operatorname{rank}X=n-1$，从而 $X$ 的 Jordan 标准形为 $J_n(0)$。于是
$$
\operatorname{rank}X^k=n-k\ne n-1,
$$
矛盾。

回到本题：

(1) 取 $A=J_2(0)$ 即可。

(2)(3) 设
$$
A=P\,\operatorname{diag}\bigl(J_{r_1}(s_1),J_{r_2}(s_2),\ldots,J_{r_m}(s_m)\bigr)P^{-1},
\qquad s_i\ne0.
$$
根据上面的结论，对每个 $i$ 取 $X_i$ 满足
$$
X_i^2=J_{r_i}(s_i).
$$
于是令
$$
X=P\,\operatorname{diag}(X_1,X_2,\ldots,X_m)P^{-1},
$$
便有 $X^2=A$。

### 5. 线性映射的维数

(1) 易验证，这里不作解答。

(2) 设 $Ax=0$ 的基础解系为 $\alpha_1,\ldots,\alpha_{n-r}$。记 $X$ 的列向量分块为 $(x_1,x_2)$，于是
$$
AX=(Ax_1,Ax_2).
$$
显然
$$
X\in\ker T\iff x_1,x_2\in\ker A.
$$
因此 $\ker T$ 的任一元素可表示为
$$
\sum_{i=1}^{n-r}k_i(\alpha_i,0)
+\sum_{j=1}^{n-r}l_j(0,\alpha_j),
$$
故
$$
\dim\ker T=2(n-r).
$$
所以
$$
\dim\operatorname{Im}T=2n-\dim\ker T=2r.
$$

### 6. 矩阵可交换

$$
AB-A-B=0,
$$
则
$$
(A-I)(B-I)=I.
$$
于是 $(A-I)$ 与 $(B-I)$ 互为逆矩阵，故
$$
(B-I)(A-I)=I.
$$
因此
$$
(A-I)(B-I)=(B-I)(A-I),
$$
即 $AB=BA$。

### 7. 集合交矩阵的行列式

暂未解决，题目有误。

### 8. 可逆矩阵子空间

事实上，不管 $n$ 是奇数还是偶数，都有
$$
\varphi(n)=1.
$$
倘若 $\varphi(n)\ge2$，则存在非零可逆矩阵 $A,B$，对任意 $k\in\mathbb C$ 都有 $A+kB$ 可逆。于是
$$
\det(A+kB)=\det(B)\det(AB^{-1}+kE)\ne0,\qquad \forall k\in\mathbb C.
$$
但是多项式
$$
f(k)=\det(AB^{-1}+kE)
$$
在复数域上总是有根，矛盾。

### 9. 两两内积为负的向量组

采用数学归纳法。$n=1$ 时结论显然成立；假设 $n-1$ 时结论成立。

令 $W=L(\alpha_1)$，则
$$
V=W\oplus W^\perp.
$$
因此可设
$$
\alpha_i=k_i\alpha_1+\beta_i,
\qquad k_i\in\mathbb R,\quad \beta_i\in W^\perp,\quad i\ge2.
$$
因为
$$
0>(\alpha_1,\alpha_i)=k_i(\alpha_1,\alpha_1),
$$
所以 $k_i<0$（$i\ge2$）。又因为
$$
\begin{aligned}
(\alpha_i,\alpha_j)
&=(k_i\alpha_1+\beta_i,k_j\alpha_1+\beta_j)\\
&=k_ik_j(\alpha_1,\alpha_1)+(\beta_i,\beta_j)<0
\qquad(i,j\ge2,\ i\ne j),
\end{aligned}
$$
且 $k_ik_j(\alpha_1,\alpha_1)>0$，所以
$$
(\beta_i,\beta_j)<0.
$$
由于 $\dim W^\perp=n-1$，根据归纳假设
$$
k-1\le(n-1)+1=n,
$$
也就是 $k\le n+1$。
