# M3_HW3

## Page 1

## Microeconomics III (4,202) - Problem Set 3

Instructions: You are encouraged to work on this homework collaboratively and to make good use of the course tutorials. You will not hand in your answers or notes. Instead, you will complete a graded 'homework checkup' before the due date. The checkup contains very similar questions with new numbers, with slight modification to adapt it to the canvas format. The checkup has a time limit and is to be solved individually, using your own notes for reference and speed.

After you complete the checkup, you will get access to detailed feedback on canvas that explains the best approach. However, you will not receive separate solutions for the questions printed here.

## 1. (Dominance)

Consider the following two lotteries

<!-- image -->

p

10

-

z

- (a) Fix z = 120 . All you know about Sophie is that she is an expected utility maximizer with an increasing u . You know nothing else about her.

For what values of p can you confidently predict which of the two lottery she prefers? And what is your prediction?

- (b) Fix p = 0 . 6 . maximizer with a strictly convex u . You know nothing else about him.

For what values of z lottery Gérard prefers? And what is your prediction?

- All you know about Gérard is that he is an expected utility (if any) can you confidently predict which of the two

Hint: At some point, it will be useful to write lottery π as a compound lottery of the following shape:

<!-- image -->

- (c) Fix p = 0 . 4 and z = 65 . All you know about Zora is that she is an expected utility maximizer with a strictly concave and strictly increasing u . You know nothing else about her.

ρ

1

p

## Page 2

Can you confidently predict which of the two lottery she prefers? And what is your prediction?

2. (Costly Learning) There are two states of the world, a and b . Both states are equally likely, π = ( 1 2 , 1 2 ) . You have the choice between two actions: A safe action S that yields payoff 1 regardless of the state, and a risky action B that yields a payoff of 2 if the state is b and 0 if the state is a .
2. (a) Which choice maximizes your expected utility, and what welfare do you achieve?
3. (b) Consider a scenario where you have the option of purchasing a signal about the state, at a cost of 1 / 5 utils. The signal matches the state with probability q = 2 / 3 , that is

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Determine your value for this information (in utils), and decide whether you want to purchase the signal.

- (c) Consider a scenario where you may purchase access to a third option A , which yields payoff 2 in state a and 0 in state B . The cost to access this option is 1 / 10 . How does this menu expansion affect your welfare, and do you choose to purchase it?
- (d) Consider a scenario where you may purchase access to both option A and the signal, at the costs given above. However, you have to make your purchase decisions before you observe the signal realization. What is your optimal decision, and how does it affect your welfare?
- (e) How does your answer to the previous question change if you can make the menu expansion purchase after you observe the signal?
3. (Costly Precision) You have the choice between three actions with state-dependent payoffs

<!-- formula-not-decoded -->

For example, if you end up picking action a 3 in state two, you earn a payoff of u 2 ( a 3 ) = 0 .

At the outset, both states are equally likely, π = (0 . 5 , 0 . 5) . Before choosing an action, you can also observe a symmetric binary signal with precision r ∈ [0 , 1] . Formally, the signal is given by S ( r ) = 〈{ + , -} , q 〉 with state-dependent probabilities

<!-- formula-not-decoded -->

## Page 3

In particular, message + is indicative of state one, and more so for larger values of r .

You can choose the level of precision, but more precise signals are more costly. In this exercise, we assume that the signal cost is quadratic in utils, so that you give up kr 2 utils in exchange for S ( r ) , where k &gt; 0 is a constant.

- (a) Determine your gross value for a signal of precision r . How much extra welfare does it help you achieve relative to the no-information benchmark?
- (b) Determine the optimal precision r for any cost parameter k &gt; 0 .

Optional Exercises (with solutions). The following exercise(s) will not be included in the graded homework checkup. The material is nevertheless relevant for the final.

1. (Bayesian updating)

A chemist is trying to determine whether a hypothesis is true (state 1 ) or false (state 0 ). She runs a series of independent experiments, one each day. Each experiment is either a success s or a failure f . However, because of measurement error, none of the experiments are fully conclusive.

Here is what she knows about the conditional probabilities:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- (a) Let p denote the chemist's prior belief that the hypothesis is true. What is her prior belief after observing a single success or failure?

Answer: By Bayes' rule (and the law of total probability),

<!-- formula-not-decoded -->

and

<!-- formula-not-decoded -->

- (b) Determine the evolution of her beliefs if she starts with a prior of p = 0 . 5 and then observes the following string of results sssss , ssfsf , fsfss or fffff . Using your favorite plotting software, sketch each belief evolution on a graph that displays time on the horizontal axis and the belief that the hypothesis is true on the vertical axis.

## Page 4

Answer: We can use the above formulas repeatedly, since her posterior from each round becomes the prior in the next round. That is,

<!-- formula-not-decoded -->

Using the same approach,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and

<!-- formula-not-decoded -->

If we plot these belief evolutions, we obtain

<!-- image -->
