<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Four — Derivatives and Partial Derivatives — Review Answers

## Accepted chapter answers

## Review Answers

**Answer 1.** The display vector has physical feature meanings `[weight_kg, redness]`. The continuity vector is used in the separate neuron arithmetic and has no such units assigned.

**Answer 2.** A secant joins two curve points and gives an interval average; a tangent gives the local slope at one point.

**Answer 3.** Geometrically, lengthening a square of side \(x\) by \(h\) adds two strips of total area \(2xh\) and a corner \(h^2\). Dividing by \(h\) gives \(2x+h\), which approaches \(2x\) as \(h\to 0\). Algebra confirms the same difference quotient.

**Answer 4.** At \(h=0\) the fraction becomes \(0/0\), which is undefined. For \(h\neq 0\) we simplify the fraction to \(20+5h\) (right side) and \(20-5h\) (left side), where \(h\) is the positive length of the interval, and then ask what value these approach as \(h\) approaches zero. That value, \(20\) m/s, is the limit, and it is the instantaneous speed. We never substitute \(h=0\) into the original fraction. For \(s(t)=t^3\), the average speed between \(1\) s and \(3\) s is \((27-1)/2=13\) m/s, while the instantaneous speed at \(2\) s is \(12\) m/s. In the quadratic example the two were equal because the distance function is quadratic and the interval is symmetric about the moment. That equality is not a general property of motion.

**Answer 5.** The derivative is

\[
f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h},
\]

provided that this two-sided limit exists and is a finite number. Here \(f\) is the function; \(x\) is the input where we measure; \(h\) is a small nonzero change in the input, positive or negative; \(f(x+h)-f(x)\) is the signed change in the output; the fraction is the average rate of change over the interval, which is the secant slope; the limit as \(h\) approaches zero is the value the fraction approaches; and \(f'(x)\) is the instantaneous rate of change, which is the tangent slope. The ordinary derivative at an interior point exists when \(f\) is defined on both sides of \(x\) and the fraction approaches one finite number as \(h\) approaches zero through positive values (the right-hand derivative) and through negative values (the left-hand derivative), and the two numbers are equal. A one-sided derivative uses only positive or only negative \(h\). At an endpoint of the domain only one side exists, so only a one-sided derivative can be defined there, and it is not an ordinary derivative. For \(|x|\) at \(0\), the fraction is \(|h|/h\), which is \(1\) for positive \(h\) and \(-1\) for negative \(h\). Both one-sided derivatives exist, but they differ, so there is no single limit and no ordinary derivative.

**Answer 6.** The sign gives the local direction of change: a positive derivative means the output rises as the input rises, and a negative derivative means it falls. The size gives the local sensitivity: a large magnitude means a small change of input changes the output a lot. At \(x=-2\) and \(x=2\) the sensitivity is the same (\(4\)) and the directions are opposite. A zero derivative means that the instantaneous rate of change at that point is zero, so the tangent line there is horizontal. It does not necessarily mean that the function is constant throughout a neighbourhood of the point: \(x^2\) has \(f'(0)=0\), yet it rises on both sides of \(0\). At a differentiable interior minimum or maximum the derivative is zero, but the converse is false: a minimum, a maximum and a stationary inflection all have a horizontal tangent, so a zero derivative alone cannot classify the point; more evidence is needed.

**Answer 7.** Write \(x^n\) as a product of \(n\) factors of \(x\). When every factor becomes \(x+h\), the terms of first order in \(h\) pick \(h\) from exactly one factor and \(x\) from the other \(n-1\) factors. There are \(n\) such choices, so the coefficient of \(h\) is \(nx^{n-1}\). Every remaining new term contains at least \(h^2\), so after subtracting \(x^n\) and dividing by \(h\) it still contains \(h\) and vanishes in the limit. The argument covers positive integer exponents only. It does not prove the same formula for negative or fractional exponents. The negative integer case is developed in Chapter Five, and fractional exponents are not developed in this chapter.

**Answer 8.** The constant rule: the derivative of a constant \(c\) is \(0\). The sum rule: the derivative of a sum is the sum of the derivatives. The constant-multiple rule: the derivative of \(c\,f(x)\) is \(c\,f'(x)\). For \(F(x)=3x^2+2x+1\): \(3x^2\) gives \(6x\) (constant multiple and power rule), \(2x\) gives \(2\), and \(1\) gives \(0\). Therefore \(F'(x)=6x+2\), and \(F'(2)=6(2)+2=14\).

**Answer 9.** The derivative of \(e^x\) is \(e^x\): the rate of change equals the function's own value. The derivative of \(\ln x\) is \(1/x\) for \(x>0\). Because \(1/x>0\), \(\ln x\) increases for every \(x>0\). Because \(1/x\) decreases as \(x\) grows (it is \(2\) at \(x=0.5\), \(1\) at \(x=1\), \(0.5\) at \(x=2\), \(0.25\) at \(x=4\)), the increase becomes slower and slower.

**Answer 10.** Forward: \((f(2.5)-f(2))/0.5=(6.25-4)/0.5=4.5\), absolute error \(0.5\). Central: \((f(2.5)-f(1.5))/1=(6.25-2.25)/1=4\), absolute error \(0\). The central difference divides by \(2h\) because the two points it uses are \(h\) below and \(h\) above \(x\), a total horizontal distance of \(2h\). It is exact here because \(f\) is quadratic and the arithmetic is exact. For other functions it is generally more accurate than the forward difference at a suitable step size, but not necessarily exact.

**Answer 11.** Approximation error comes from using a small but nonzero \(h\) instead of the limit; it generally becomes smaller as \(h\) becomes smaller. Floating-point rounding error comes from the computer's limited precision: for very small \(h\), \(f(x+h)\) and \(f(x)\) are almost equal, and their subtraction can lose significant digits. This error generally becomes more significant at very small step sizes, but it does not grow smoothly or necessarily at every step, so the total error does not simply rise at each smaller step. In the recorded experiment the errors fall over the larger steps and are larger at the smallest steps, with irregular changes between: the central error at \(h=10^{-6}\) (\(1.63\times10^{-10}\)) is larger than at \(h=10^{-5}\) and at \(h=10^{-7}\) (\(5.86\times10^{-11}\) each). The smallest forward error among the tested steps was at \(h=10^{-8}\) and the smallest central error at \(h=10^{-5}\) (tied, to the printed precision, with \(h=10^{-7}\)). These are measured results for this function and this computing precision, not universal optimal step sizes.

**Answer 12.** Numerical gradient checking changes a parameter by a small amount, recomputes the quantity of interest, and estimates the rate of change with a finite difference, to compare with an analytically or automatically calculated derivative. Agreement supports the calculation at the tested point, to within the numerical accuracy of the estimate. It does not prove the derivative formula in general, and it does not show that the point tested is representative. A numerical experiment illustrates a derivation; it does not replace the general proof.

**Answer 13.** The partial derivative is

\[
\frac{\partial f}{\partial u}=\lim_{h\to 0}\frac{f(u+h,\,v)-f(u,v)}{h},
\]

the rate of change of \(f\) when only \(u\) moves and every other input is held at its current value, provided that this two-sided limit exists and is finite. The symbol \(\partial\) signals that the function has several inputs and that the others are held fixed; \(\mathrm{d}\) is used when only one input is in play. For the continuity neuron, changing \(w_1\) by \(h\) changes \(z\) by \(hx_1\), so \(\partial z/\partial w_1=x_1=0.6\). In the same way \(\partial z/\partial w_2=x_2=0.8\). The bias is added directly to the score rather than multiplied by an input, so changing \(b\) by \(h\) changes \(z\) by exactly \(h\), and \(\partial z/\partial b=1\).

**Answer 14.** They measure how the score \(z\) responds to each parameter. The loss depends on \(z\) only through the activation and the loss function, so the sensitivity of the loss to a parameter includes the sensitivities of those later steps as further factors. A score sensitivity of \(1\) does not imply an activation sensitivity or a loss sensitivity of \(1\). In Chapter Five the chain rule multiplies the score sensitivities by the activation and loss sensitivities.

## Complete companion answers preserved from the former combined chapter

### Q4-01 — Answer

The display vector has physical feature meanings `[weight_kg, redness]`; the continuity vector preserves separate neuron arithmetic and has no such units assigned.

### Q4-02 — Answer

A secant joins two curve points and gives an interval average; a tangent gives the local slope at one point.

### Q4-03 — Answer

Geometrically, lengthening a square of side \(x\) by \(h\) adds two strips of total area \(2xh\) and a corner \(h^2\). Dividing by \(h\) gives \(2x+h\), which approaches \(2x\) as \(h\to0\). Algebra confirms the same difference quotient.

### Q4-04 — Answer

Sign gives local rising or falling direction; magnitude gives local sensitivity.

### Q4-05 — Answer

\(w_2,x_1,x_2,\) and \(b\) remain fixed; only \(w_1\) changes.
