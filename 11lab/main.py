import algorithms as alg

if __name__ == "__main__":
    assert alg.reverse_number(1234) == 4321
    assert alg.reverse_number(1200) == 21
    assert alg.reverse_number(0) == 0
    print("reverse_number: OK")
    
    assert alg.gcd(48, 18) == 6
    assert alg.gcd(10, 0) == 10
    assert alg.gcd(0, 7) == 7
    print("gcd: OK")
    
    assert alg.rick_prime(17) is True
    assert alg.rick_prime(2) is True
    assert alg.rick_prime(1) is False
    assert alg.rick_prime(0) is False
    assert alg.rick_prime(-3) is False
    assert alg.rick_prime(25) is False
    print("rick_prime: OK")
    
    assert alg.fibonacci(0) == 0
    assert alg.fibonacci(1) == 1
    assert alg.fibonacci(6) == 8
    print("fibonacci: OK")
    
    assert alg.max_increasing_len([1, 3, 5, 2, 4]) == 3
    assert alg.max_increasing_len([]) == 0
    assert alg.max_increasing_len([5, 4, 3]) == 1
    assert alg.max_increasing_len([7]) == 1
    print("max_increasing_len: OK")
    
    assert abs(alg.sqrt_newton(25, 1e-6) - 5.0) <= 1e-6
    assert alg.sqrt_newton(0) == 0.0
    print("sqrt_newton: OK")
    
    assert alg.second_max([10, 20, 4, 45, 99]) == 45
    assert alg.second_max([-10, -5, -20]) == -10
    assert alg.second_max([5]) is None
    assert alg.second_max([5, 5, 5]) == float("-inf")
    print("second_max: OK")
    
    assert alg.count_primes_up_to(10) == 4
    assert alg.count_primes_up_to(2) == 1
    assert alg.count_primes_up_to(1) == 0
    print("count_primes_up_to: OK")

    print("Все базовые пройдены успешно!")