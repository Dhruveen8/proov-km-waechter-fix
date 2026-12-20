# What I checked, and what the agent got wrong

## What the agent got wrong

The first push contained the repair, but the full project still had two open checks. The ProoV screen showed 82%. That made the difference between the test suite passing and the whole assignment passing visible. The breakdown analysis was still a stub, and this file was still a template.

## What I checked before I accepted its work

The regression test checks that 14,900 km works out to about 99.33% wear. The boundary check used 11,999 km and 12,000 km since service to confirm the alert flips at exactly 80% of 15,000 km. The acceptance script checked both rule values in the code and in the config. The sample report also ran with its missing reading and still counted all five cars.

## What the data actually said

The 26 cars that broke down had averaged about 11,678 km since service, compared with 7,261 km for the other 94. They also averaged more daily kilometers and a higher load factor. Lifetime mileage differed by only about 146 km on average, and both groups averaged about 5.9 years old. The score gives distance since service the most weight and uses daily mileage and load for the rest. It ranks cars within this sample and does not estimate an individual probability of breakdown.
