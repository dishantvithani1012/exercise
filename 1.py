Implement a Java program demonstrating package hierarchy and access control using public and default access modifiers.Sure! Below is an example of a Java program that demonstrates package hierarchy and access control using public and default access modifiers.

     
package com.example.package1;
public class ClassA {
    public void publicMethod() {
        System.out.println("This is a public method in ClassA.");
    }

    void defaultMethod() {
        System.out.println("This is a default method in ClassA.");
    }
}

// File: com/example/package2/ClassB.java
package com.example.package2;
import com.example.package1.ClassA;

public class ClassB {
    public void useClassA() {
        ClassA obj = new ClassA();
        obj.publicMethod(); // This works
        // obj.defaultMethod(); // This would cause a compilation error
    }
}



package com.example.package2;
public class Main {
    public static void main(String[] args) {
        ClassB classB = new ClassB();
        classB.useClassA();
    }
}