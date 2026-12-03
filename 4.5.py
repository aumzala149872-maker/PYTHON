# Q5. SINGLE, MULTILEVEL AND MULTIPLE INHERITANCE

# ----- Single Inheritance -----

class Parent:
    def show_parent(self):
        print("Parent class")

class Child(Parent):
    def show_child(self):
        print("Child class")

c = Child()
c.show_parent()
c.show_child()


# ----- Multilevel Inheritance -----

class GrandParent:
    def show_grandparent(self):
        print("GrandParent class")

class Parent2(GrandParent):
    def show_parent(self):
        print("Parent class")

class Child2(Parent2):
    def show_child(self):
        print("Child class")

c2 = Child2()
c2.show_grandparent()
c2.show_parent()
c2.show_child()


# ----- Multiple Inheritance -----

class Father:
    def show_father(self):
        print("Father class")

class Mother:
    def show_mother(self):
        print("Mother class")

class Child3(Father, Mother):
    def show_child(self):
        print("Child class")

c3 = Child3()
c3.show_father()
c3.show_mother()
c3.show_child()
