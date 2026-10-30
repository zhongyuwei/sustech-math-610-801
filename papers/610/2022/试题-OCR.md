# 南方科技大学 2022 年数学分析考研试题

## 1. 计算极限

$$
\lim_{x\to0}\frac{x^{\tan x-\sin x}-1}{x^3\ln x}.
$$

> 原 PDF 注：回忆版分母中 $x$ 的次方是 $2$，我擅自改为 $3$！

## 2. 方向导数与隐函数

(1) 已知函数
$$
f(x,y)=e^{x+y^2}+\sin(x^2y),
$$
求 $f(x,y)$ 在 $(0,0)$ 点沿方向
$$
\vec l=\left(\frac12,\frac{\sqrt3}{2}\right)
$$
的方向导数。

(2) $z=f(x,y)$ 是方程
$$
z^2y-xz^3-1=0
$$
所确定的隐函数，试求
$$
\frac{\partial z}{\partial x},\qquad \frac{\partial z}{\partial y}.
$$

## 3. 用 Lagrange 乘数法求距离

用 Lagrange 乘数法求 $\mathbb R^3$ 中原点 $O$ 到直线
$$
\begin{cases}
x+y+\dfrac z2+\dfrac92=0,\\[4pt]
x-\dfrac y2-z-9=0
\end{cases}
$$
的距离。

## 4. 证明

设函数 $f(x)\in C[0,1]$，$f(0)=0$，证明：
$$
\int_0^1|f(x)|\,dx\le \int_0^1|f'(x)|\,dx.
$$

## 5. 计算曲线积分

计算
$$
\oint_C (y^2-y)\,dx+(z^2-z)\,dy+(x^2-x)\,dz,
$$
其中 $C$ 是
$$
x^2+y^2+z^2=1,\qquad x+y+z=0
$$
的交线，从上往下看 $C$ 的方向是逆时针。

## 6. 曲面积分的最小值

已知 $\Sigma$ 是一封闭光滑曲面，且方向指向外侧，
$$
I=\iint_{\Sigma}(x^3-x)\,dy\,dz+(y^3-y)\,dz\,dx+(z^3-z)\,dx\,dy.
$$
确定封闭光滑曲面 $\Sigma$，使得 $I$ 的值最小，并求出 $I$ 的值。

## 7. 证明

对任意 $p>0$，证明：
$$
\lim_{a\to+\infty}\int_a^{a+p}\sin(x^2)\,dx=0.
$$

## 8. 证明

设 $f(x)$ 在区间 $[a,b]$ 内连续，且存在二阶导数。求证：存在 $c\in[a,b]$，使得
$$
f''(c)=\frac{f(a)+f(b)-2f(m)}{(b-m)^2},
\qquad m=\frac{a+b}{2}.
$$

## 9. 积分数列与级数

已知数列
$$
a_n=\int_0^{\pi/4}\tan^n x\,dx.
$$

(1) 求证：当 $n\ge2$ 时，
$$
\frac{1}{2(n+1)}<a_n<\frac{1}{2(n-1)}.
$$

(2) 讨论级数
$$
\sum_{n=1}^{\infty}\left(\frac1{2n}-a_n\right)
$$
的敛散性。

## 10. 证明数列收敛

设函数
$$
f(x)=\sum_{k=1}^{\infty}c_kx^k,
$$
其中对任意 $k$，$c_k>0$，且满足
$$
\sum_{k=1}^{\infty}c_k=1.
$$
定义数列 $\{a_n\}$：
$$
a_0=0,\qquad a_{n+1}=f(a_n)\quad(n\ge0).
$$
求证：$\lim_{n\to\infty}a_n$ 存在。
