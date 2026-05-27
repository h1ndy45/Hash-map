from XahFunc import *


def TestPutAndGet():
    ht = HashTable(5)
    ht.put("a", 1)
    ht.put("b", 2)
    if ht.get("a") != 1: return False
    if ht.get("b") != 2: return False
    if ht.size != 2: return False
    return True


def TestUpdateValue():
    ht = HashTable(5)
    ht.put("x", 10)
    ht.put("x", 20)
    if ht.get("x") != 20: return False
    if ht.size != 1: return False
    return True


def TestGetMissing():
    ht = HashTable(5)
    if ht.get("no") != "<не найдено>": return False
    return True


def TestDelete():
    ht = HashTable(5)
    ht.put("key", 123)
    ht.delete("key")
    if ht.get("key") != "<не найдено>": return False
    if ht.size != 0: return False
    return True


def TestContains():
    ht = HashTable(5)
    ht.put("apple", 5)
    if not ht.contains("apple"): return False
    if ht.contains("banana"): return False
    return True


def TestIsEmpty():
    ht = HashTable(5)
    if not ht.is_empty(): return False
    ht.put("first", 1)
    if ht.is_empty(): return False
    ht.delete("first")
    if not ht.is_empty(): return False
    return True


def TestSizeMethod():
    ht = HashTable(5)
    if ht.size != 0: return False
    ht.put("one", 1)
    ht.put("two", 2)
    if ht.size != 2: return False
    ht.delete("one")
    if ht.size != 1: return False
    return True


def TestRehash():
    ht = HashTable(initial_capacity=2, load_factor=0.5)
    ht.put("k1", 1)
    old_cap = ht.capacity
    ht.put("k2", 2)
    if ht.capacity != old_cap * 2: return False
    if ht.get("k1") != 1: return False
    if ht.get("k2") != 2: return False
    return True


def TestShrink():
    ht = HashTable(initial_capacity=8)
    ht.put(0, 0)
    ht.put(1, 1)
    ht.put(2, 2)
    ht.put(3, 3)
    ht.put(4, 4)
    ht.put(5, 5)

    ht.delete(0)
    ht.delete(1)
    ht.delete(2)
    ht.delete(3)

    old_cap = ht.capacity
    ht._shrink()

    if ht.capacity != old_cap // 2:
        return False
    if ht.size != 2:
        return False
    if ht.get(4) != 4:
        return False
    if ht.get(5) != 5:
        return False
    return True


def TestWrappers():
    ht = create_hash_table(3)
    put(ht, "one", 1)
    put(ht, "two", 2)
    if get(ht, "one") != 1: return False
    if not contains(ht, "two"): return False
    if is_empty(ht): return False
    if size(ht) != 2: return False
    delete(ht, "one")
    if get(ht, "one") != "<не найдено>": return False
    return True


def RunAllHashTableTests():
    test_functions = [
        TestPutAndGet,
        TestUpdateValue,
        TestGetMissing,
        TestDelete,
        TestContains,
        TestIsEmpty,
        TestSizeMethod,
        TestRehash,
        TestShrink,
        TestWrappers
    ]
    ready = 0
    error = 0
    error_func = []
    for test_func in test_functions:
        result = test_func()
        if result:
             ready += 1
        else:
            error += 1
            error_func.append(test_func)
    return ready, error, error_func


if __name__ == "__main__":
    ready, error, error_list = RunAllHashTableTests()
    print("пройдено: ",ready)
    print("не прошло: ",error, error_list)

