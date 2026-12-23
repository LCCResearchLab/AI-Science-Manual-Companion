# Chapter Three — Exercises

## Practical Exercises

1. Explain every symbol in `f(x)=2x+1`; compute `f(0.24)` by hand and with a complete Python program.  
2. Tabulate linear vs affine at `x` in `{0,1,-1}`.  
3. Show two affine steps equal `6x+2.5` at `x=0.24` with complete code.  
4. Reproduce the 3/4 affine fruit table; state the impossibility proof in your own words.  
5. Run the complete nonlinear architecture on all four fruit points.  
6. Build the compounding table that approaches `e`.  
7. Compute `2*3`, `2^3` (two cubed), `log2(8)`, `exp(2)`, `ln(exp(2))`.  
8. Reproduce the six-row activation comparison table.  
9. Reproduce the softmax panel numbers including the neg-log penalty.  
10. Reproduce the three saturation increments.  
11. Bridge Chapter Two’s `z=0.24` into all three activations.  
12. In one paragraph, say why Book Five might care about gated nonlinearities.  
13. **Two vectors, one score.** Write a program that holds `x_display = [0.24, 0.70]` and `x_neuron = [0.6, 0.8]`, computes the continuity `z` from `x_neuron` only, and prints which of the digits `0.24` is a mass, a score and a demo logit.  
14. **Inference with fixed parameters.** Apply ReLU, sigmoid and tanh to the apple row (`z = 0.24`) and the untrained banana row (`z = 0.35`) with `w` and `b` fixed. Show that the parameters are unchanged and that the banana sigmoid exceeds the apple sigmoid.  
15. **Different logits.** Repeat the softmax of Section 7 for `logit_apple = 1.20`, `logit_orange = 0.40`. Explain why the result depends on the *gap* between the logits, not on the digits `0.24`.
