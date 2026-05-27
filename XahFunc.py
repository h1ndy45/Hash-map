class HashTable:

    def __init__(self, initial_capacity=100, load_factor=0.75, shrink_factor=0.25):#инициализация таблицы
        self.capacity = initial_capacity
        self.load_factor = load_factor
        self.shrink_factor = shrink_factor
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0


    def _hash(self, key):#вычисление хеша
        return hash(key) % self.capacity


    def _rehash(self):#расширение таблицы
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


    def _shrink(self):#сжатие таблицы
        old_buckets = self.buckets
        self.capacity //= 2
        if self.capacity < 1:
            self.capacity = 1
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


    def put(self, key, value):#добавление/обновление
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1
        if self.size > self.capacity * self.load_factor:
            self._rehash()


    def get(self, key):#получение значения
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        return "<не найдено>"


    def delete(self, key):#удаление ключа
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return

    def contains(self, key):#проверка наличия
        idx = self._hash(key)
        for k, _ in self.buckets[idx]:
            if k == key:
                return True
        return False


    def size(self):
        return self.size


    def is_empty(self):
        return self.size == 0


def create_hash_table(initial_capacity=100):
    return HashTable(initial_capacity)


def _hash(hash_table, key):
    return hash_table._hash(key)


def put(hash_table, key, value):
    hash_table.put(key, value)


def get(hash_table, key):
    return hash_table.get(key)


def delete(hash_table, key):
    hash_table.delete(key)


def contains(hash_table, key):
    return hash_table.contains(key)


def size(hash_table):
    return hash_table.size


def is_empty(hash_table):
    return hash_table.is_empty()


if __name__ == "__main__":
    ht = create_hash_table(5)
    put(ht, 5, 5)
    put(ht, 'fun', 45)
    get(ht, 'fun')
    contains(ht, 'fun')
    print(get(ht, 'fun'))
    print(contains(ht, 'fun'))
    delete(ht, 'fun')
    print(get(ht, 'fun'))
    print(contains(ht, 'fun'))
