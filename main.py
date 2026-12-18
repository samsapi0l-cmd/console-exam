import argparse
import ex1_and_ex2
import sys
# Обе границы rng.randint(a, b) включены. Для --one-miss используйте args.one_miss.

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--min", type=int, required=True)
    parser.add_argument("--max", type=int, required=True)
    parser.add_argument("--left", type=int, required=True)
    parser.add_argument("--right", type=int, required=True)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--length", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--one-miss", action="store_true")
    args = parser.parse_args(argv)
    # Проверьте ограничения и вызовите свои функции.
    if args is None: 
        parser.print_help() # если нет никаких аргументов, выводим справку
        return 0
    if args.length < 1 or args.count < 1:
        print("ОШИБКА: число попыток и длина серии должны быть положительными числами.")
        return 1
    if args.min > args.max:
        print("ОШИБКА: нижняя граница не может быть больше или равна верхней.")
        return 1
    if args.left > args.right:
        print("ОШИБКА: левая граница не может быть больше или равна правой.")
        return 1
    result = ex1_and_ex2.random_series(args.seed, args.min, args.max, args.count, args.length, args.left, args.right, args.one_miss)
    print_list(result[0])
    print(result[1])
    print(result[2])
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))