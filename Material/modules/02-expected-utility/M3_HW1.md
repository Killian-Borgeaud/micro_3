# M3_HW1

## Page 1

## Microeconomics III (4,202) - Problem Set 1

Instructions: You are encouraged to work on this homework collaboratively and to make good use of the course tutorials. You will not hand in your answers or notes. Instead, you will complete a graded 'homework checkup' before the due date. The checkup contains very similar questions with new numbers, with slight modification to adapt it to the canvas format. The checkup has a time limit and is to be solved individually, using your own notes for reference and speed.

After you complete the checkup, you will get access to detailed feedback on canvas that explains the best approach. However, you will not receive separate solutions for the questions printed here.

1. (Equivalent lotteries) An urn contains 3 yellow balls and 3 red balls. Balls are drawn sequentially (without replacement) until one color has appeared twice. A yellow ball is worth $5 and a red ball is worth $10. The total payment is the sum of the values of all balls drawn up to (and including) the stopping draw.
2. (a) Draw this compound lottery as a tree.
3. (b) What is the equivalent simple lottery? - Describe this lottery as a tree.
4. (c) What is the expected value of this lottery?
2. (Insurance demand) Ivan is thinking about purchasing comprehensive car insurance. There are different types of plans available, and there are no legal obligations to carry this type of insurance.

The probability that Ivan will have a parking mishap in the next year is 14% . If he has a mishap, the repair will set him back $5 , 000 without insurance. His disposable income over the next year is $6 , 000 , an amount that would almost entirely disappear if he has an incident without carrying insurance.

Assume that Ivan has the choice between two plans:

- Plan A costs $800 and offers a full coverage in the case of an accident.
- Plan B costs only $450 , but includes a deductible of $2 , 000 . This means that in case of an accident, Ivan has to pay the first $2 , 000 out of his own pocket, and the insurance provides the remaining $3 , 000 .

Of course, Ivan can also refrain from purchasing insurance altogether.

Ivan is an expected utility maximizer with a vNM utility index

<!-- formula-not-decoded -->

where m x is Ivan's remaining disposable income.

- (a) Represent this risky choice in a decision matrix. Point out the states, the acts and the outcomes.

## Page 2

- (b) What are the relevant outcomes X in this choice?
- (c) Describe Ivan's decision as a choice between three gambles in ∆ X .
- (d) How does Ivan rank his options? What decision will he take?
3. (Investment choice) An investor with increasing, concave vNM utility index u ( x ) = ln( x ) and wealth w can invest in a safe asset and a risky asset. The safe asset cost 1 and yields a return of 1 with certainty. The risky asset costs q and yields a return H ∈ ( q, ∞ ) with probability p and L ∈ [0 , q ) with probability 1 -p .
- (a) Denote by s the amount of the safe and r the amount of the risky asset purchased. Assuming short sales are not allowed, write down the agent's portfolio optimization problem.
- (b) Determine how much of the risky investment the agent purchases for any feasible combination of parameters.
4. (Pessimistic preference) Suppose there exists a utility index v : X → R such that the following is a utility representation for ≿ over gambles ∆ X :

<!-- formula-not-decoded -->

With this utility function, the decision maker evaluates each lottery by the worst possible element. So if there is even the slightest positive probability of a terrible outcome, the decision maker will evaluate the lottery as if she was going to obtain this outcome for sure. It embodies a form of extreme pessimism under uncertainty: 'If something bad can happen, it will happen.'

- (a) Is ≿ complete and transitive?

If yes, argue why. If no, provide a counterexample.

- (b) Is ≿ independent?

If yes, argue why. If no, provide a counterexample.

- (c) Is ≿ continuous?

If yes, argue why. If no, provide a counterexample.

Optional Exercises (with solutions). The following exercise(s) will not be included in the graded homework checkup. The material is nevertheless relevant for the final.

1. (Necessity of vNM axioms) Consider a preference ≿ that can be represented by an expected utility representation for some utility index u : X → R ,

<!-- formula-not-decoded -->

- (a) Prove that ≿ is independent.

## Page 3

Answer: Consider any three lotteries π , ρ , σ ∈ ∆ X and any α ∈ (0 , 1) . We need to establish the equivalence between the statements

<!-- formula-not-decoded -->

We can prove this by expressing everything in terms of expected utility, using standard tricks from algebra (associativity of sums and distributivity of multiplication),

<!-- formula-not-decoded -->

At each step of the way, we are merely rearranging, subtracting common terms or dividing by a positive common multiplier, which means all the inequalities are equivalent.

- (b) Prove that ≿ is continuous.

Answer: Suppose there are three lotteries that are ranked as π ≻ ρ ≻ σ . Stating this in terms of expected utility, we can equivalently write

<!-- formula-not-decoded -->

Let β = U ( π ) -U ( ρ ) U ( π ) -U ( σ ) . Note that by the inequality above, the nominator and the denominator are both strictly positive, so β &gt; 0 . Moreover, the denominator is strictly larger than the nominator, so β &lt; 1 .

Finally, we verify that β π +(1 -β ) σ ∼ ρ using expected utility, relying on the distributive property of multiplication and reassembling terms:

## Page 4

<!-- formula-not-decoded -->

Hence, we have found β ∈ (0 , 1) such that β π +(1 -β ) σ ∼ ρ , establishing continuity.

Note: Together, these results establish the necessity of the axioms for an expected utility representation. The harder part of the vNM theorem is to show that continuity and independence are also sufficient to ensure that the preference admits an expected utility representation. Due to time constraints, we will take that part by faith.
