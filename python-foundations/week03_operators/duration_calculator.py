"""Week 3 assignment: test-duration calculator.

Estimate how long a test suite takes from the number of tests, the average
seconds per test and the number of parallel workers.

Run it from the python-foundations folder:
    python week03_operators/duration_calculator.py
"""

# Name your constants instead of scattering "magic numbers" through the code.
SECONDS_PER_MINUTE = 60

# TODO 1: read the number of tests, average seconds per test and worker count.
test_count = int(input("Number of tests: "))
avg_time = int(input("Average seconds per test: "))
worker_count = int(input("Worker count: "))
# TODO 2: calculate the estimated total duration.
print(f'Taotal Duration: {test_count*avg_time}')
# TODO 3: show it as hours, minutes and seconds using // and %.
total_minutes = avg_time//60;
print(total_minutes//60, total_minutes%60, avg_time%60)
# TODO 4: decide what zero tests, zero workers and negative values should do.
test_count<=0 and worker_count<=0 and print ('Tests and Worker should be > 0')
# TODO 5: record normal, boundary and invalid examples in notes.md.

