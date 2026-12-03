# Feature: Movie ticket booking

## Scenario 1: Successful booking
Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books 2 tickets  
Then the booking succeeds  
And 18 seats remain available.

## Scenario 2: Minimum eligible age and exact capacity
Given a movie has 3 available seats  
And a customer is 13 years old  
When the customer books 3 tickets  
Then the booking succeeds  
And 0 seats remain available.

## Scenario 3: Underage customer
Given a movie has 20 available seats  
And a customer is 12 years old  
When the customer books 1 ticket  
Then the booking fails due to the age requirement  
And 20 seats remain available.

## Scenario 4: Zero tickets
Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books 0 tickets  
Then the booking fails due to invalid quantity  
And 20 seats remain available.

## Scenario 5: Negative ticket quantity
Given a movie has 20 available seats  
And a customer is 25 years old  
When the customer books -2 tickets  
Then the booking fails due to invalid quantity  
And 20 seats remain available.

## Scenario 6: Insufficient seats
Given a movie has 3 available seats  
And a customer is 25 years old  
When the customer books 4 tickets  
Then the booking fails due to insufficient seats  
And 3 seats remain available.

## Scenario 7: Sold-out movie
Given a movie has 0 available seats  
And a customer is 25 years old  
When the customer books 1 ticket  
Then the booking fails because the movie is sold out  
And 0 seats remain available.

## Scenario 8: Booking after the last seat is sold
Given a movie has 1 available seat  
And a customer is 25 years old  
When the customer successfully books the last ticket  
And attempts to book another ticket  
Then the second booking fails because the movie is sold out  
And 0 seats remain available.
