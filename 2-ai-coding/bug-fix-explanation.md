# AI Coding – Ride-Hailing Trip Analyzer

## 1. Project Description
I used Generative AI to generate Python code for a Ride-Hailing Trip Analyzer. The program analyzes trip data and calculates useful statistics such as average fare and cancellation rate.

## 2. AI-Generated Code
The original AI-generated program calculated fare per kilometer by dividing fare by distance. It also calculated the average fare per kilometer and cancellation rate.

## 3. Bug Identified
The original code did not handle trips with zero distance.

When fare was divided by zero, the program generated an infinite value. This could affect the accuracy of the analysis.

## 4. How I Found the Bug
I tested the program with a sample dataset containing a trip with zero distance.

I observed that the fare-per-kilometer calculation produced an invalid result.

## 5. Fix Applied
I modified the code to:

- Identify trips with zero distance.
- Exclude invalid rows before calculating fare per kilometer.
- Calculate the median fare per kilometer.
- Exclude trips where fare per kilometer is greater than three times the median.
- Count and report excluded trips.

## 6. Testing

| Test Case | Expected Behaviour |
|---|---|
| Normal trip | Included in analysis |
| Zero-distance trip | Excluded |
| High fare-per-km trip | Excluded if above 3× median |
| Cancelled trip | Included in cancellation calculation |
| Empty valid dataset | No division by zero |

## 7. What I Learned

I learned that AI-generated code may not handle every edge case. Testing with different inputs helped me identify a calculation issue. I also learned how to use Pandas to clean trip data and calculate accurate statistics.

