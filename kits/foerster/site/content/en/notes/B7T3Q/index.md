An observation does not need to be a finished argument. It can be a question,
an example, or a pattern worth returning to.

## A simple sum

The first $n$ positive integers add up to[^zero]

$$1 + 2 + \cdots + n = \frac{n(n + 1)}{2}.$$

### Pairing terms

Let
$$
S = 1 + 2 + \cdots + n.
$$

Since addition is commutative, we may also write the terms in reverse order:
$$
S = n + (n-1) + \cdots + 1.
$$

Add these two expressions term by term. The $k$-th term of the first sum is $k$,
and the $k$-th term of the second sum is $n+1-k$, so each pair sums to

$$
k + (n+1-k) = n+1.
$$

There are $n$ such pairs, hence
$$
2S = \underbrace{(n+1) + (n+1) + \cdots + (n+1)}_{n \text{ terms}} = n(n+1).
$$

Dividing by $2$ gives
$$
S = \frac{n(n+1)}{2}.
$$

### Mathematical induction

We can also prove the formula by induction. Let $P(n)$ be the statement
$1 + 2 + \cdots + n = \dfrac{n(n+1)}{2}$.

**Base case**: for $n = 1$, the left side is $1$ and the right side is
$\frac{\displaystyle 1 \cdot 2}{\displaystyle 2} = 1$, so $P(1)$ holds.

**Inductive step**: assume $P(m)$ holds for some $m \ge 1$, that is,
$$
1 + 2 + \cdots + m = \frac{m(m+1)}{2}.
$$

Then
$$
\begin{align*}
  1 + 2 + \cdots + m + (m+1)
    &= \frac{m(m+1)}{2} + (m+1) \\
    &= \frac{m(m+1) + 2(m+1)}{2} \\
    &= \frac{(m+1)(m+2)}{2},
\end{align*}
$$

which is exactly $P(m+1)$. By the principle of mathematical induction, $P(n)$
holds for all positive integers $n$.

## Keep the connection

This note belongs to a larger [conversation about notebooks](page:notes/KK7GB/index).

[^zero]: The formula also holds for $n = 0$ if the empty sum is defined as zero.
