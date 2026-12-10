
# 1. SINGLE INHERITANCE

print("1. SINGLE INHERITANCE")

class Father:
    def father_method(self):
        print("This is Father class")

class Son(Father):
    def son_method(self):
        print("This is Son class")

obj1 = Son()
obj1.father_method()
obj1.son_method()


# 2. MULTIPLE INHERITANCE

print("\n2. MULTIPLE INHERITANCE")

class Father:
    def father_method(self):
        print("Father property")

class Mother:
    def mother_method(self):
        print("Mother property")

class Child(Father, Mother):
    def child_method(self):
        print("Child property")

obj2 = Child()
obj2.father_method()
obj2.mother_method()
obj2.child_method()


# 3. MULTILEVEL INHERITANCE

print("\n3. MULTILEVEL INHERITANCE")

class Grandfather:
    def grandfather_method(self):
        print("Grandfather class")

class Father(Grandfather):
    def father_method(self):
        print("Father class")

class Son(Father):
    def son_method(self):
        print("Son class")

obj3 = Son()
obj3.grandfather_method()
obj3.father_method()
obj3.son_method()


# 4. HIERARCHICAL INHERITANCE

print("\n4. HIERARCHICAL INHERITANCE")

class Parent:
    def parent_method(self):
        print("Parent class")

class Child1(Parent):
    def child1_method(self):
        print("First child class")

class Child2(Parent):
    def child2_method(self):
        print("Second child class")

obj4 = Child1()
obj5 = Child2()

obj4.parent_method()
obj4.child1_method()

obj5.parent_method()
obj5.child2_method()


# 5. HYBRID INHERITANCE

print("\n5. HYBRID INHERITANCE")

class A:
    def method_a(self):
        print("Class A")

class B(A):
    def method_b(self):
        print("Class B")

class C(A):
    def method_c(self):
        print("Class C")

class D(B, C):
    def method_d(self):
        print("Class D")

obj6 = D()

obj6.method_a()
obj6.method_b()
obj6.method_c()
obj6.method_d()
