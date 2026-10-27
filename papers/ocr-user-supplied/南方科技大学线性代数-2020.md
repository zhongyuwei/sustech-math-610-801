# 南方科技大学 2020 年高等代数考研试题

## 1. 证明可逆

设 $A_{m\times n}$ 为实矩阵，且 $\operatorname{rank}A=n$。证明：$A^{\mathsf T}A$ 是可逆矩阵。

## 2. 秩的不等式

设 $A,B$ 都是 $m\times n$ 实矩阵，证明：
$$
\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B.
$$

## 3. 矩阵方程

设
$$
C=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad
D=\begin{pmatrix}u&v\\w&z\end{pmatrix}.
$$

(1) 证明：只有当 $a+d=0$ 或 $ad-bc=0$ 时，才有非零矩阵 $D$ 使得
$$
CD+DC=0.
$$

(2) 如果有 $a,b,c,d$ 且 $a+d=0$，求所有满足 $CD+DC=0$ 的矩阵 $D$。

## 4. 正交对角化

已知
$$
A=
\begin{pmatrix}
0&1&1&-1\\
1&0&-1&1\\
1&-1&0&1\\
-1&1&1&0
\end{pmatrix}.
$$
求正交矩阵 $Q$，使得 $Q^{\mathsf T}AQ$ 成对角形。

## 5. 秩一扰动的逆矩阵

(1) 设
$$
A=I+uv^{\mathsf T},
$$
其中 $I$ 为 $n$ 阶单位矩阵，$u,v$ 是 $n$ 维列向量。当满足什么条件时 $A$ 可逆？在此条件下求 $A$ 的逆矩阵。

(2) 设
$$
H=B+uv^{\mathsf T},
$$
其中 $B$ 是可逆矩阵，$u,v$ 是 $n$ 维列向量。如果
$$
1+v^{\mathsf T}B^{-1}u\ne0,
$$
试用 $u,v,B^{-1}$ 表示 $H$ 的逆矩阵。

## 6. 三对角矩阵

已知
$$
A=
\begin{pmatrix}
2&-1&0&\cdots&0&0\\
-1&2&-1&\cdots&0&0\\
0&-1&2&\cdots&0&0\\
\vdots&\vdots&\vdots&\ddots&\vdots&\vdots\\
0&0&0&\cdots&2&-1\\
0&0&0&\cdots&-1&2
\end{pmatrix}.
$$

(1) 求 $|A|$。

(2) 证明：$A$ 的所有特征值大于零。

## 7. 行列式不等式

设 $A$ 正定。证明：
$$
|A|\le a_{11}a_{22}\cdots a_{nn},
$$
其中 $a_{ii}$（$i=1,2,\ldots,n$）是 $A$ 的主对角线上的元素。

## 8. 子空间和为直和的充要条件

设 $V_1,\ldots,V_s$ 是线性空间 $V$ 的 $s$ 个子空间。证明：和 $\sum_{i=1}^sV_i$ 是直和的充要条件是
$$
V_i\cap\left(\sum_{j=1}^{i-1}V_j\right)=\{0\},
\qquad i=2,\ldots,s.
$$

> 原 PDF 页面带有“跟锦数学 wxgzh / zhangzujin.cn”水印。

## 9. 转置矩阵

已知 $A$ 为复矩阵。证明：

(1) $A$ 的特征值与 $A^{\mathsf T}$ 的特征值相同；

(2) $A$ 与 $A^{\mathsf T}$ 相似。
