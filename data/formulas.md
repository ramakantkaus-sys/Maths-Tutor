# Algebra Formulas

## Quadratic Equation
For a quadratic equation $ax^2 + bx + c = 0$, the solutions are given by the quadratic formula:
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
The discriminant is $\Delta = b^2 - 4ac$.
- If $\Delta > 0$, there are two distinct real roots.
- If $\Delta = 0$, there is exactly one real root.
- If $\Delta < 0$, there are two complex conjugate roots.

## Logarithms
- $\log_b(xy) = \log_b(x) + \log_b(y)$
- $\log_b(x/y) = \log_b(x) - \log_b(y)$
- $\log_b(x^k) = k \log_b(x)$
- Change of base formula: $\log_b(x) = \frac{\ln(x)}{\ln(b)}$

# Calculus Formulas

## Derivatives
- Power Rule: $\frac{d}{dx} x^n = nx^{n-1}$
- Product Rule: $\frac{d}{dx} [f(x)g(x)] = f'(x)g(x) + f(x)g'(x)$
- Quotient Rule: $\frac{d}{dx} [\frac{f(x)}{g(x)}] = \frac{f'(x)g(x) - f(x)g'(x)}{[g(x)]^2}$
- Chain Rule: $\frac{d}{dx} f(g(x)) = f'(g(x))g'(x)$
- $\frac{d}{dx} \sin(x) = \cos(x)$
- $\frac{d}{dx} \cos(x) = -\sin(x)$
- $\frac{d}{dx} e^x = e^x$
- $\frac{d}{dx} \ln(x) = \frac{1}{x}$

## Integrals
- $\int x^n dx = \frac{x^{n+1}}{n+1} + C$ (for $n \neq -1$)
- $\int \frac{1}{x} dx = \ln|x| + C$
- $\int e^x dx = e^x + C$
- $\int \cos(x) dx = \sin(x) + C$
- $\int \sin(x) dx = -\cos(x) + C$

# Probability

## Basic Probability
- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- Conditional Probability: $P(A|B) = \frac{P(A \cap B)}{P(B)}$
- Independent Events: $P(A \cap B) = P(A)P(B)$

## Bayes' Theorem
$$P(A|B) = \frac{P(B|A)P(A)}{P(B)}$$

# Trigonometry
- $\sin^2(x) + \cos^2(x) = 1$
- $\tan(x) = \frac{\sin(x)}{\cos(x)}$
- $\sin(2x) = 2\sin(x)\cos(x)$
- $\cos(2x) = \cos^2(x) - \sin^2(x) = 2\cos^2(x) - 1 = 1 - 2\sin^2(x)$

# Linear Algebra

## Matrices
- Matrix Multiplication: If A is $m \times n$ and B is $n \times p$, AB is $m \times p$.
- Determinant of 2x2 matrix $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ is $ad - bc$.
- Inverse of 2x2 matrix: $\frac{1}{ad-bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$
