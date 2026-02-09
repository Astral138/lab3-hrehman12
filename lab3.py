#
# Author: Hashir Rehman
# Student Number: 102345246
#
# Place the code for your lab 3 here.  Read the specs carefully.  
#
# To test, run the following command :
#     python test_lab3.py
#


class DoublyLinked:

    class Node:
        def __init__(self, data, next = None, prev = None):
            self.data = data
            self.next = next
            self.prev = prev
            pass

        def get_data(self):
            return self.data
            pass

        def get_next(self):
            return self.next
            pass

        def get_previous(self):
            return self.prev
            pass

    def __init__(self, data = None):
        self.front = None
        self.back = None
        pass

    def get_front(self):
        return self.front
        pass

    def get_back(self):
        return self.back
        pass

    def push_front(self, data):
        new_node = self.Node(data)

        if self.front is None:
            self.front = self.back = new_node
        else:
            new_node.next = self.front
            self.front.prev = new_node
            self.front = new_node
        pass

    def push_back(self,data):
        new_node = self.Node(data)

        if self.back is None:
            self.front = self.back = new_node
        else:
            self.back.next = new_node
            new_node.prev = self.back
            self.back = new_node
        pass

    def pop_front(self):
        if self.front is None:
            raise IndexError("pop_front() used on empty list")

        value = self.front.data

        if self.front == self.back:
            self.front = self.back = None
        else:
            self.front = self.front.next
            self.front.prev = None

        return value
        pass

    def pop_back(self):
        if self.back is None:
            raise IndexError("pop_back() used on empty list")

        value = self.back.data

        if self.front == self.back:
            self.front = self.back = None
        else:
            self.back = self.back.prev
            self.back.next = None

        return value
        pass


class Sentinel:

    class Node:
        def __init__(self, data, next = None, prev = None):
            self.data = data
            self.next = next
            self.prev = prev
            pass

        def get_data(self):
            return self.data
            pass

        def get_next(self):
            return self.next
            pass

        def get_previous(self):
            return self.prev
            pass

    def __init__(self, data = None):
        self.sentinel = self.Node(data)
        self.sentinel.next = self.sentinel
        self.sentinel.prev = self.sentinel
        pass

    def get_front(self):
        if self.sentinel.next == self.sentinel:
            return None
        return self.sentinel.next
        pass

    def get_back(self):
        if self.sentinel.prev == self.sentinel:
            return None
        return self.sentinel.prev
        pass

    def push_front(self, data):
        new_node = self.Node(data)

        first = self.sentinel.next
        new_node.next = first
        new_node.prev = self.sentinel
        self.sentinel.next = new_node
        first.prev = new_node
        pass

    def push_back(self,data):
        new_node = self.Node(data)

        last = self.sentinel.prev
        last.next = new_node
        new_node.prev = last
        new_node.next = self.sentinel
        self.sentinel.prev = new_node
        pass

    def pop_front(self):
        first = self.sentinel.next
        if first == self.sentinel:
            raise IndexError('pop_front() used on empty list')

        value = first.data

        second = first.next
        self.sentinel.next = second
        second.prev = self.sentinel
        return value
        pass

    def pop_back(self):
        last = self.sentinel.prev
        if last == self.sentinel:
            raise IndexError('pop_back() used on empty list')

        value = last.data

        second_last = last.prev
        second_last.next = self.sentinel
        self.sentinel.prev = second_last

        return value
        pass






