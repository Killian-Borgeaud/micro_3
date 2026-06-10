# M3_02_scalarproduct

## Page 1

## The Scalar Product in Economics

Mich` ele M¨ uller-Itten, University of St. Gallen

## Mathematical Background

The scalar product between two vectors ⃗ a = ( a 1 , a 2 , ..., a n ) and ⃗ b = ( b 1 , b 2 , ..., b n ) of equal length is defined as the number

<!-- formula-not-decoded -->

Visually, it can be obtained by projecting one of the vectors in the direction of the other vector, and then taking the product of the two resulting vector norms. As depicted in Figure 1a, if the angle between the two vectors is of size α , then the projection of ⃗ a onto ⃗ b is of length || ⃗ a || cos( α ), which is then multiplied with the length || ⃗ b || . Since the scalar product is symmetric, the same would hold if we projected ⃗ b onto ⃗ a instead, for again we would obtain ⃗ a · ⃗ b = || ⃗ a || || ⃗ b || cos ( α ).

<!-- image -->

(a) The scalar product.

⃗ x

′

(b) Linear optimization.

Figure 1: Visual representations.

In linear optimization problems that are of the form max ⃗ x ⃗ c · ⃗ x , this also means that the only 'valuable' part of a vector ⃗ x is the one that is collinear with ⃗ c . Anything perpendicular to that direction does not contribute anything to the objective value. In Figure 1b, we represent this situation visually, by highlighting two vectors ⃗ x and ⃗ x ′ of different length, that nevertheless have the same projection onto ⃗ c . Note that it does not really matter whether we represent ⃗ x as an arrow or a point in the plane, the basic lesson is the same: Equally good options all lie on the same perpendicular line to ⃗ c .

⃗ x

⃗ c

## Page 2

## In Economics

Many important concepts in economics are captured by scalar multiplication, often with respect to the vector of prior probabilities ⃗ π (or a vector of prices). In firm theory, expected profit maximization can be written as max ⃗ t ⃗ π · ⃗ t , where t i denotes the net transfer to the firm in state i . Expected utility maximization can be written as max x ⃗ π · ⃗ u ( x ), where u i ( x ) denotes the utility of choosing x conditional on state i .

In a utility plot where the axes denote the statewise payoffs, we can represent expected utility maximization as a search for the highest point 'in the direction of the prior'. Similarly, in a wealth diagram where the axes denote statewise wealth, points with equal expected wealth lie on the same line that is perpendicular to the prior.
