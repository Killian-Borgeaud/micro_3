# Gilboa_vNM

## Page 1

## B Formal Models

## B.1 Utility Maximization

## B.1.1 Definitions

Suppose there is a set of alternatives X . A binary relation 7 on X is simply a set of ordered pairs of elements from X , that is, 7 H X -X , with the interpretation that for any two alternatives x ; y A X ,

<!-- formula-not-decoded -->

also denoted

<!-- formula-not-decoded -->

means ''alternative x is at least as good as alternative y in the eyes of the decision maker'' or ''given the choice between x and y , the decision maker may choose x .''

It is useful to define two binary relations associated with 7 , which are often called the symmetric and the asymmetric parts of 7 . Specifically, let us introduce the following definitions. First, we define the inverse of the relation 7 :

<!-- formula-not-decoded -->

that is, y 6 x if and only if x 7 y (for any x , y ). The symbol 6 was selected to make y 6 x and x 7 y similar, but it is a new symbol and requires a new definition.

Do not confound the relation 7 between alternatives and the relation b between their utility values. Later, when we have a representation of 7 by a utility function, we will be able to do precisely that-to think of

<!-- formula-not-decoded -->

## Page 2

as equivalent to

<!-- formula-not-decoded -->

but this equivalence is the representation we seek, and until we prove that such a function u exists, we should be careful not to confuse 7 with b . 1

Next define the symmetric part of 7 to be the relation @H X -X defined by

<!-- formula-not-decoded -->

that is, for every two alternatives x ; y A X ,

<!-- formula-not-decoded -->

Intuitively, x 7 y means ''alternative x is at least as good as alternative y in the eyes of the decision maker,'' and x @ y means ''the decision maker finds alternatives x and y equivalent'' or ''the decision maker is indifferent between alternatives x and y .''

The asymmetric part of 7 is the relation 1 H X -X defined by

<!-- formula-not-decoded -->

that is, for every two alternatives x ; y A X ,

<!-- formula-not-decoded -->

Intuitively, x 1 y means ''the decision maker finds alternative x strictly better than alternative y .''

## B.1.2 Axioms

The main axioms that we impose on 7 are as follows.

Completeness For every x ; y A X , x 7 y or y 7 x .

(Recall that or in mathematical language is inclusive unless otherwise stated. That is, ''A or B'' should be read as ''A or B or possibly both'').

The completeness axiom states that the decision maker can make up her mind between any two alternatives. This means that at each and every possible instance of choice between x and y something will be chosen. But it also means, implicitly, that we expect some regularity in these choices: x is always chosen (and then we would say that x 1 y ), or y is always chosen ð y 1 x Þ , or sometimes x is chosen and sometimes y . But this latter case would be modeled as equivalence ð x @ y Þ , and the implicit assumption is that the choice between x and y would be completely random. If, for instance, the decision maker chooses x on even dates and y on odd dates, it would seem inappropriate to say that she is indifferent between the two options. In fact, we may find that the language is too restricted to represent the decision maker's preferences. The decision maker may seek variety and always choose the option that has not been chosen on the previous day. In this case, one would like to say that preferences are history- or contextdependent and that it is, in fact, a modeling error to consider preferences over x and y themselves (rather than, say, on sequences of x 's and y 's). More generally, when we accept the completeness axiom we do not assume only that at each given instance of choice one of the alternatives will end up being chosen. We also assume that it is meaningful to define preferences over the alternatives, and that these alternatives are informative enough to tell us anything that might be relevant for the decision under discussion.

1. Observe that the sequence of symbols x b y need not make sense at all because the elements of X need not be numbers or vectors or any other mathematical entities.

## Page 3

Transitivity For every x ; y ; z A X , if ( x 7 y and y 7 z ), then y 7 z .

Transitivity has a rather obvious meaning, and it almost seems like part of the definition of preferences. Yet, it is easy to imagine cyclical preferences. Moreover, such preferences may well occur in group decision making, for instance, if the group is using a majority vote. This is the famous Condorcet paradox (see section 6.2 of the main text). Assume that there are three alternatives, X ¼ f x ; y ; z g and that one-third of society prefers

<!-- formula-not-decoded -->

one-third

<!-- formula-not-decoded -->

and the last third

<!-- formula-not-decoded -->

It is easy to see that when every two pairs of alternatives come up for a separate majority vote, there is a two-thirds majority for x 1 y , a two-thirds majority for y 1 z , but also a two-thirds majority for z 1 x .

## Page 4

In other words, a majority vote may violate transitivity and even generate a cycle of strict preferences: x 1 y 1 z 1 x .

Once we realize that this can happen in a majority vote in a society, we can imagine how this can happen inside the mind of a single individual as well. Suppose Daniel has to choose among three cars, and he ranks them according to three criteria, such as comfort, speed, and price. He finds it hard to quantify and trade off these criteria, so he decides to adopt the simple rule that if one alternative is better than another according to most criteria, then it should be preferred. In this case Daniel can be thought of as if he were the aggregation of three decision makers-one who cares only about comfort, one who cares only about speed, and one who cares only about price-where his decision rule as a ''society'' is to follow a majority vote. Then Daniel would find that his preferences are not transitive. But if this happens, we expect him to be confused about the choice and to dislike the situation of indecision. Thus, even if the transitivity axiom does not always hold, it is generally accepted as a desirable goal.

## B.1.3 Result

We are interested in a representation of a binary relation by a numerical function. Let us first define this concept more precisely.

A function u : X ! R is said to represent 7 if, for every x ; y A X ,

<!-- formula-not-decoded -->

Proposition 1 Let X be finite. Let 7 be a binary relation on X , i.e., 7 H X -X . The following are equivalent: (i) 7 is complete and transitive; (ii) there exists a function u : X ! R that represents 7 .

## B.1.4 Generalization to a Continuous Space

In many situations of interest, the set of alternatives is not finite. If we consider a consumer who has preferences over the amount of wine she consumes, the amount of time she spends in the pool, or the amount of money left in her bank account, we are dealing with variables that are continuous and that therefore may assume infinitely many values. Thus, the set X , which may be a set of vectors of such variables, is infinite.

Physicists might say that the amount of wine can only take finitely many values because there are a finite number of particles in a glass of wine (and perhaps also in the world). This is certainly true of the amount of money-it is only measured up to cents. And the accuracy

## Page 5

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

indicates that we are not at an optimal (interior) point. Condition (B.2) is a powerful tool in identifying optimal points. It says that small changes in the budget allocation, in other words, small changes along the boundary of the budget constraint, will not yield an improvement.

## B.3.6 Comments

Two important comments are in order. First, the previous arguments are not restricted to a feasible set defined by a simple budget constraint, that is, by a linear inequality. The feasible set may be defined by one or many nonlinear constraints. What is crucial is that it be convex.

Second, condition (B.2) is necessary only if the optimal solution is at a point where the sets involved-the feasible set and the ''better than'' set-are smooth enough to have a unique tangent (supporting hyperplane, that is, a hyperplane defined by a linear equation that goes through the point in question, and such that the entire set is on one of its sides). An optimal solution may exist at a point where one of the sets has kinks, and in this case slopes and derivatives may not be well defined.

Still, the first-order conditions, namely, the equality of slopes (or ratios of derivatives) are sufficient for optimality in convex problems, that is, problems in which both the feasible set and the ''better than'' sets are convex. It is therefore a useful technique for finding optimal solutions in many problems. Moreover, it provides us with very powerful insights. In particular, the marginal way of thinking about alternatives, which we saw in the economic interpretation, appears in many problems within and outside of economics.

## B.4 vNM's Theorem

## B.4.1 Setup

vNM's original formulation involved decision trees in which compound lotteries were explicitly modeled. We use here a more compact formulation, due to Niels-Erik Jensen and Peter Fishburn, 5 which implicitly assumes that compound lotteries are simplified according to Bayes' formula. Thus, lotteries are defined by their distributions, and the notion of mixture implicitly supposes that the decision maker is quite sophisticated in terms of his probability calculations.

5. N. E. Jensen, ''An Introduction to Bernoullian Utility Theory,'' pts. I and II, Swedish Journal of Economics 69 (1967): 163-183, 229-247; P. C. Fishburn, Utility Theory for Decision Making (New York: Wiley, 1970).

## Page 6

Let X be a set of alternatives. X need not consist of sums of money or consumption bundles, and it may include outcomes such as death.

The objects of choice are lotteries. We can think of a lottery as a function from the set of outcomes, X , to probabilities. That is, if P is a lottery and x is an outcome, P ð x Þ is the probability of getting x if we choose lottery P . It will be convenient to think of X as potentially infinite, as is the real line, for example. At the same time, we don't need to consider lotteries that may assume infinitely many values. We therefore assume that while X is potentially infinite, each particular lottery P can only assume finitely many values.

The set of all lotteries is therefore

<!-- formula-not-decoded -->

Observe that the expression P x A X P ð x Þ ¼ 1 is well defined thanks to the finite support condition that precedes it.

A mixing operation is performed on L , defined for every P ; Q A L and every a A ½ 0 ; 1  as follows: a P þð 1   a Þ Q A L is given by

<!-- formula-not-decoded -->

for every x A X . The intuition behind this operation is of conditional probabilities. Assume that I offer you a compound lottery that will give you the lottery P with probability a and the lottery Q with probability ð 1   a Þ . You can ask what is the probability of obtaining a certain outcome x , and observe that it is indeed a times the conditional probability of x if you get P plus ð 1   a Þ times the conditional probability of x if you get Q .

Since the objects of choice are lotteries, the observable choices are modeled by a binary relation on L , 7 H L -L .

## B.4.2 The vNM Axioms

The vNM axioms are

Weak order 7 is complete and transitive.

Continuity For every P ; Q ; R A L , if P 1 Q 1 R , there exist a ; b A ð 0 ; 1 Þ such that a P þð 1   a Þ R 1 Q 1 b P þð 1   b Þ R :

## Page 7

Independence For every P ; Q ; R A L , and every a A ð 0 ; 1 Þ , P 7 Q if and only if a P þð 1   a Þ R 7 a Q þð 1   a Þ R .

The weak order axiom is not very different from the same assumption in chapter 2 of the main text. The other two axioms are new and deserve a short discussion.

## B.4.3 Continuity

Continuity may be viewed as a technical condition needed for the mathematical representation and for the proof to work. To understand its meaning, consider the following example, supposedly challenging continuity. Assume that P guarantees one dollar, Q guarantees zero dollars, and R guarantees death. You are likely to prefer one dollar to no dollars, and no dollars to death. That is, you would probably exhibit preferences P 1 Q 1 R . The axiom then demands that for a high enough a &lt; 1, you will also exhibit the preference

<!-- formula-not-decoded -->

namely, that you will be willing to risk your life with probability ð 1   a Þ in order to gain one dollar. The point of the example is that you are supposed to say that no matter how small the probability of death ð 1   a Þ , you will not risk your life for one dollar.

A counterargument to this example (suggested by Howard Raiffa) is that we often do indeed take such risks. For instance, suppose you are about to buy a newspaper, which costs one dollar. But you see that it is freely distributed on the other side of the street. Would you cross the street to get it at no cost? If you answer in the affirmative, you are willing to accept a certain risk, albeit very small, of losing your life (in traffic) in order to save one dollar.

This counterargument can be challenged in several ways. For instance, you may argue that even if you don't cross the street, your life is not guaranteed with probability 1. Indeed, a truck driver who falls asleep may hit you anyway. In this case, we are not comparing death with probability 0 to death with probability ð 1   a Þ . And, the argument goes, it is possible that if you had true certainty on your side of the street, you would not have crossed the street, thereby violating the axiom.

It appears that framing also matters in this example. I may be about to cross the street in order to get the free copy of the newspaper, but if you stop me and say, ''What are you doing? Are you nuts, to risk your life this way? Think of what could happen! Think of your family!'' I might cave in and give up the free paper. It is not obvious which behavior is more relevant, namely, the decision making without the guilt-inducing speech or with it. Presumably, this depends on the application.

## Page 8

In any event, we understand the continuity axiom. Moreover, if we consider applications that do not involve extreme risks such as death, it appears to be a reasonable assumption.

## B.4.4 Independence

The independence axiom is related to dynamic consistency. However, it involves several steps. Consider the following four choice situations:

1. You are asked to make a choice between P and Q.
2. Nature will first decide whether, with probability ð 1   a Þ , you get R, and then you have no choice to make. Alternatively, with probability a , nature will let you choose between P and Q.
3. The choices are as in (2), but you have to commit to making your choice before you observe Nature's move.
4. You have to choose between two branches. In one, Nature will first decide whether, with probability ð 1   a Þ , you get R, or, with probability a , you get P. The second branch is identical, with Q replacing P.

Clearly, (4) is the choice between a P þð 1   a Þ R and a Q þð 1   a Þ R . To relate the choice in (1) to that in (4), we can use (2) and (3) as intermediary steps. Compare (1) and (2). In (2), if you are called upon to act, you are choosing between P and Q. At that point R will be a counterfactual world. Why would it be relevant? Hence, it is argued, you can ignore the possibility that did not happen, R, and make your decision in (2) identical to that in (1).

The distinction between (2) and (3) has to do only with the timing of your decision. Should you make different choices in these scenarios, you would not be dynamically consistent. It is as if you plan in (3) to make a given choice, but when you get the chance to make it, you do (or would like to do) something else in (2). Observe that when you make a choice in (3), you know that this choice is conditional on getting to the decision node. Hence, the additional information you have should not change this conditional choice.

Finally, the alleged equivalence between (3) and (4) relies on changing the order of your move (to which you already committed) and Nature's move. As such, this is an axiom of reduction of compound lotteries, assuming that the order of the draws does not matter as long as the distributions on outcomes, induced by your choices, are the same.

## Page 9

<!-- image -->

## B.4.5 The Theorem

Finally, the theorem can be stated.

Theorem 3 (vNM) Let there be given a relation 7 H L -L . The following are equivalent: (i) 7 satisfies weak order, continuity, and independence; (ii) there exists u : X ! R such that, for every P ; Q A L ,

<!-- formula-not-decoded -->

Moreover, in this case u is unique up to a positive linear transformation (plt). That is, v : X ! R satisfies, for every P ; Q A L ,

<!-- formula-not-decoded -->

if and only if there are a &gt; 0 and b A R such that v ð x Þ ¼ au ð x Þ þ b for every x A X .

Thus, we find that the theory of expected utility maximization is not just one arbitrary generalization of expected value maximization. There are quite compelling reasons to maximize expected utility (in a normative application) as well as to believe that this is what people naturally tend to do (in a descriptive application). If we put aside the more technical condition of continuity, we find that expected utility maximization is equivalent to following a weak order that is linear in probabilities; this linearity is basically what the independence axiom says.

## B.5 Ignoring Base Probabilities

The disease example discussed in section 5.4.1 of the main text illustrates that people often mistake P ð A j B Þ for P ð B j A Þ . In that example, if you had the disease, the test would show it with probability 90 percent; if you didn't, the test might still show a false positive with probability 5 percent. Suppose you took the test and you tested positive. What was the probability of your actually having the disease?
