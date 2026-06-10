# M3_05_learning_en

## Page 1

Learning Michèle Müller-Itten

## Page 2

*[high visual content — prefer .pages/p002.png]*

## Learning

- What is information?
- Oxford Dictionary: 'Facts provided about something or someone.'

<!-- image -->

## Page 3

*[high visual content — prefer .pages/p003.png]*

## Learning

- What is information?
- Oxford Dictionary: 'Facts provided about something or someone.'
- Example: The traffic light is green.
- Useful?

<!-- image -->

## Page 4

## Learning

- What is information?
- Oxford Dictionary: 'Facts provided about something or someone.'
- Example: The traffic light is green.
- Yes, because of correlation with 'no cross-traffic' and 'legal to cross'.
- Useful?

<!-- image -->

## Page 5

## Learning

- What is information?
- Oxford Dictionary: 'Facts provided about something or someone.'
- Example: The traffic light is green.
- Yes, because of correlation with 'no cross-traffic' and 'legal to cross'.
- Useful?
- So far, we have only talked about likelihoods of lottery outcomes.
- No language for correlation.
- No way of expressing 'instrumental value' of a signal.
- We need to take a step back and introduce the more structured approach of probability theory.

<!-- image -->

## Page 6

## Probability 101

## A probability space consists of

- a state space I that lists all possible states of the world,
- events E ⊆ I (or E ∈ 2 I ),
- Pr ( I ) = 1,
- a probability measure Pr : 2 I → [ 0 , 1 ] such that
- Pr ( E ∪ F ) = Pr ( E ) + Pr ( F ) whenever E ∩ F = ∅ .
- Idisioint mutellsive

<!-- image -->

## Page 7

## Probability 101

## A probability space consists of

- a state space I that lists all possible states of the world,
- events E ⊆ I (or E ∈ 2 I ),
- Pr ( I ) = 1,
- a probability measure Pr : 2 I → [ 0 , 1 ] such that
- Pr ( E ∪ F ) = Pr ( E ) + Pr ( F ) whenever E ∩ F = ∅ .

## In this class,

- I is finite
- ⇒ Pr ( E ) = ∑ i ∈ E p ( i ) for a probability mass function p .

<!-- image -->

## Page 8

## Events

- Events allow us to describe things that are jointly determined by the same underlying random process.
- Example:
- B: 'The dice is at at least 4.'
- A: 'The dice is even.'

<!-- formula-not-decoded -->

Learning

<!-- image -->

<!-- image -->

## Page 9

## Events

- Events allow us to describe things that are jointly determined by the same underlying random process.
- Example:
- B: 'The dice is at at least 4.'
- A: 'The dice is even.'
- Describe a suitable state space and probability measure to calculate the marginal and joint probabilities of these events.

<!-- image -->

## Page 10

## Events

- Events allow us to describe things that are jointly determined by the same underlying random process.
- Example:
- B: 'The dice is at at least 4.'
- A: 'The dice is even.'
- Describe a suitable state space and probability measure to calculate the marginal and joint probabilities of these events.
- Events E and F are independent if and only if Pr ( E F ) = Pr ( E ) Pr ( F ) .
- joint probability
- ∩ × product of marginals

<!-- image -->

## Page 11

*[high visual content — prefer .pages/p011.png]*

## Careful!

- Independence of Events has nothing to do with independence of a preference.
- Independent does not mean 'mutually exclusive'.

<!-- image -->

## Page 12

## Learning, revisited

- If events E and F are not independent, then each is (at least partially) informative regarding the other.
- Knowing E allows us to revise the likelihood of F . 1
- The conditional probability of E given F is defined
- 'Knowing E " = 'knowing the true state is in the set E ". q f

as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## Page 13

## Learning, revisited

- If events E and F are not independent, then each is (at least partially) informative regarding the other.
- Knowing E allows us to revise the likelihood of F .
- 'Knowing E " = 'knowing the true state is in the set E ".
- The conditional probability of E given F is defined as

<!-- formula-not-decoded -->

<!-- image -->

## Page 14

*[high visual content — prefer .pages/p014.png]*

## Tree representation

<!-- image -->

∩

¬

∩

∩

¬

¬

∩

¬

Learning F tells us which subtree we are in.

<!-- formula-not-decoded -->

## Page 15

## Laws of probability

From the definition of conditional probability, it follows that

- Law of Total Probability:

<!-- formula-not-decoded -->

multiply along and sum across all branches with E

## Page 16

## Laws of probability

From the definition of conditional probability, it follows that

- Law of Total Probability:

<!-- formula-not-decoded -->

multiply along and sum across all branches with E

<!-- formula-not-decoded -->

rewrite the tree with E / ¬ E on the first level

<!-- formula-not-decoded -->

## Page 17

## Laws of probability

From the definition of conditional probability, it follows that

- Law of Total Probability:

<!-- formula-not-decoded -->

multiply along and sum across all branches with E

- Bayes' Rule: Pr ( F | E ) = Pr ( F ) Pr ( E ) Pr ( E | F ) .

rewrite the tree with E / ¬ E on the first level

- No learning from independent events:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## Page 18

## Example: Learning from medical test

<!-- image -->

- An HIV test has a false negative rate of 0.03% and a false positive rate of 1.5%.
- A friend of yours has just received a positive HIV test.
- How likely is it that he has the virus?

<!-- image -->

## Page 19

## Example: Learning from medical test

- An HIV test has a false negative rate of 0.03% and a false positive rate of 1.5%.
- A friend of yours has just received a positive HIV test.
- How likely is it that he has the virus?

It depends...

<!-- image -->

## Page 20

- There are four states of the world:
- h + Your friend is healthy and tests positive.
- h -Your friend is healthy and tests negative.
- v + Your friend has HIV and tests positive.
- v -Your friend has HIV and tests negative.

<!-- image -->

## Page 21

- There are four states of the world:
- h + Your friend is healthy and tests positive.
- h -Your friend is healthy and tests negative.
- v + Your friend has HIV and tests positive.
- v -Your friend has HIV and tests negative.
- You just learned event { h + , v + } .

The test came back positive.

<!-- image -->

## Page 22

- There are four states of the world:
- h + Your friend is healthy and tests positive.
- h -Your friend is healthy and tests negative.
- v + Your friend has HIV and tests positive.
- v -Your friend has HIV and tests negative.
- You just learned event { h + , v + } .

The test came back positive.

- You want to know the probability of event { v + , v -} conditional on knowing { h + , v + } .

How likely is it that my friend is HIV positive?

<!-- image -->

## Page 23

- There are four states of the world:
- h + Your friend is healthy and tests positive.
- h -Your friend is healthy and tests negative.
- v + Your friend has HIV and tests positive.
- v -Your friend has HIV and tests negative.
- You just learned event { h + , v + } .

The test came back positive.

- You want to know the probability of event { v + , v -} conditional on knowing { h + , v + } .

How likely is it that my friend is HIV positive?

- You know some conditional probabilities:
- Pr ( { h + , v + } | { h + , h -} ) = 1 . 5 %
- Pr ( { h -, v -} | { v -, v + } ) = 0 . 03 %

<!-- image -->

## Page 24

*[high visual content — prefer .pages/p024.png]*

- The missing information: How prevalent is the virus?

<!-- image -->

## Page 25

*[high visual content — prefer .pages/p025.png]*

- ·
- The missing information: How prevalent is the virus? 9 p v.v 7
- Let q denote your ex-ante probability of the virus.

<!-- image -->

## Page 26

*[high visual content — prefer .pages/p026.png]*

- The missing information: How prevalent is the virus?
- Let q denote your ex-ante probability of the virus.

<!-- formula-not-decoded -->

<!-- image -->

## Page 27

*[high visual content — prefer .pages/p027.png]*

- The missing information: How prevalent is the virus?
- Let q denote your ex-ante probability of the virus.

Bayes' rule says:

<!-- formula-not-decoded -->

<!-- image -->

## Page 28

*[high visual content — prefer .pages/p028.png]*

- The missing information: How prevalent is the virus?
- Let q denote your ex-ante probability of the virus.

<!-- formula-not-decoded -->

The base rate is important!

<!-- image -->

## Page 29

*[high visual content — prefer .pages/p029.png]*

- If q = 0, nobody has the virus.
- All positives are false positives.

Your friend does not have the virus either.

<!-- image -->

## Page 30

*[empty text — see .pages/p030.png]*

## Page 31

*[empty text — see .pages/p031.png]*

## Page 32

*[empty text — see .pages/p032.png]*

## Page 33

*[empty text — see .pages/p033.png]*

## Page 34

*[empty text — see .pages/p034.png]*

## Page 35

*[empty text — see .pages/p035.png]*

## Page 36

*[empty text — see .pages/p036.png]*

## Page 37

*[empty text — see .pages/p037.png]*

## Page 38

*[empty text — see .pages/p038.png]*

## Page 39

*[empty text — see .pages/p039.png]*

## Page 40

*[empty text — see .pages/p040.png]*

## Page 41

*[empty text — see .pages/p041.png]*

## Page 42

*[empty text — see .pages/p042.png]*

## Page 43

*[empty text — see .pages/p043.png]*

## Page 44

*[empty text — see .pages/p044.png]*

## Page 45

*[empty text — see .pages/p045.png]*

## Page 46

*[empty text — see .pages/p046.png]*

## Page 47

*[empty text — see .pages/p047.png]*

## Page 48

*[empty text — see .pages/p048.png]*

## Page 49

*[empty text — see .pages/p049.png]*

## Page 50

*[empty text — see .pages/p050.png]*

## Page 51

## Simpson's Paradox

- A pharmaceutical company has developed a new drug to treat arthritis.
- The company recruits 1200 arthritis patients:
- 600 men
- 600 women
- During the trial,
- 600 participants receive the a mere sugar pill (placebo)
- 600 participants receive the drug (treatment)
- At the end of the trial, each subject's status is recorded as either 'Recovered' or 'Not recovered'.

<!-- image -->

## Page 52

- The pharmaceutical company presents the results:
- For women:
- The recovery rate is better in the treatment group (135 / 450 = 30 % versus 30 / 150 = 20 % ).

|           | recovered   | not recovered   |       |
|-----------|-------------|-----------------|-------|
| treatment | 135         | 315             | = 450 |
| placebo   | 30          | 120             | = 150 |
|           | = 165       | = 435           |       |

<!-- image -->

## Page 53

- The pharmaceutical company presents the results:
- For women:
- The recovery rate is better in the treatment group (135 / 450 = 30 % versus 30 / 150 = 20 % ).
- For men:
- The recovery rate is better in the treatment group (105 / 150 = 70 % versus 270 / 450 = 60 % ).
- Are you convinced that the drug is effective?

|           | recovered   | not recovered   |     |
|-----------|-------------|-----------------|-----|
| treatment | 135         | 315             | 450 |
| placebo   | 30          | 120             | 150 |
|           | = 165       | = 435           |     |

|           | recovered   | not recovered   |     |
|-----------|-------------|-----------------|-----|
| treatment | 105         | 45              | 150 |
| placebo   | 270         | 180             | 450 |
|           | = 375       | = 225           |     |

<!-- image -->

## Page 54

*[high visual content — prefer .pages/p054.png]*

- How about the overall numbers?

<!-- image -->

## Page 55

*[empty text — see .pages/p055.png]*

## Page 56

*[empty text — see .pages/p056.png]*

## Page 57

*[empty text — see .pages/p057.png]*

## Page 58

## Discussion

- What happened?
- The spontaneous recovery rate is lower for women than men (20% versus 60% placebo rates).
- The drug ended up being given primarily to women (450 versus 150 patients).

<!-- image -->

## Page 59

## Discussion

- What happened?
- The spontaneous recovery rate is lower for women than men (20% versus 60% placebo rates).
- The drug ended up being given primarily to women (450 versus 150 patients).
- The over-representation of men in the placebo group makes that group look 'too attractive'.

<!-- image -->

## Page 60

## Discussion

- What happened?
- The spontaneous recovery rate is lower for women than men (20% versus 60% placebo rates).
- The drug ended up being given primarily to women (450 versus 150 patients).
- The over-representation of men in the placebo group makes that group look 'too attractive'.
- In metric-speak: The unbalanced treatment assignment with respect to the confounding variable 'gender' biases the effect in the overall sample.

<!-- image -->

## Page 61

## Discussion

- What happened?
- The spontaneous recovery rate is lower for women than men (20% versus 60% placebo rates).
- The drug ended up being given primarily to women (450 versus 150 patients).
- The over-representation of men in the placebo group makes that group look 'too attractive'.
- In metric-speak: The unbalanced treatment assignment with respect to the confounding variable 'gender' biases the effect in the overall sample.
- In probability-speak: It is false to assume that

Pr ( recovered | placebo ) and Pr ( recovered | treatment ) are the same for men and women.

<!-- image -->
