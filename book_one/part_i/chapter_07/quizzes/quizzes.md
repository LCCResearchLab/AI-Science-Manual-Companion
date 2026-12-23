<!--
Authors: Lisik · Cursik · Chatik
Project: From Document to Evidence
-->

# Chapter Seven — Automatic Differentiation and Neural Network Learning — Review Questions

## Accepted chapter questions

## Review Questions

**Question 1.** How does finite difference differ from automatic differentiation?

**Question 2.** Why does the saturated example begin with a large loss but learn slowly?

**Question 3.** Why did training on the apple alone also increase the banana's predicted apple activation? What does this demonstrate about the difference between optimization and generalization?

## Complete companion questions preserved from the former combined chapter

**Q4-12.** What does `requires_grad=True` request?

**Q4-13.** Where does PyTorch store leaf-tensor gradients?

**Q4-14.** Why does calling `backward()` twice on the same graph normally error?

**Q4-15.** How can two backward calls intentionally accumulate gradients?

**Q4-16.** How does finite difference differ from automatic differentiation?

**Q4-17.** Why does the saturated example begin with a large loss but learn slowly?

**Q4-18.** Why does lower loss on one apple not prove fruit competence?

**Q4-22.** Name the three phases of one learning step and the result of each. Why is backpropagation not a direct inversion of the desired output, and which PyTorch call performs each phase?

**Q4-24.** Why did training on the apple alone also increase the banana's predicted apple activation? What does this demonstrate about the difference between optimization and generalization?
