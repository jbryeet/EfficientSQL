# EfficientSQL

Ask a question in plain English and get a database query (SQL) back.

Example: "Show all students who scored above 80" becomes
`SELECT * FROM students WHERE score > 80;`

## Why
Big AI models are good at this but costly to run. This project tests how well
a small model can do it on a normal laptop.

## Plan
1. Measure how well a small model does before training
2. Train it with LoRA, which updates only a small add-on to the model
3. Shrink it so it uses less memory and runs faster
4. Put it online as a web service



