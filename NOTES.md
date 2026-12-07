# Coding Student Tutor — Notes

Original AI-authored seed notes. Not a complete curriculum or expert-reviewed textbook.


## note-001 — Python: Variables and numeric types

A variable name refers to an object. Integers represent whole numbers; floats approximate real numbers. Assignment binds a name and does not declare a permanently fixed type. For numeric calculations, distinguish true division from floor division. The / operator returns a floating-point result for integer operands; // rounds the quotient down toward negative infinity. Convert input strings explicitly before arithmetic.

Example:
```python
a = 7
b = 2
print(a / b)
print(a // b)
print(-7 // 2)
```

Expected output:
```text
3.5
3
-4
```

How it works: 7 / 2 gives 3.5. 7 // 2 floors 3.5 to 3. For -7 // 2, flooring -3.5 gives -4, not -3.

Common mistake: Do not describe floor division as always removing decimal digits; negative operands reveal the difference.

Tamil: Variable என்பது ஒரு object-ஐக் குறிக்கும் பெயர். / வகுத்தல் முடிவைத் தரும்; // முடிவை கீழ்நோக்கி round செய்யும். அதனால் -7 // 2 என்பது -4.

Thenglish: Variable-na object-ai refer panra name. / normal division; // quotient-ai keezha round pannum. Adhanala -7 // 2 result -4.


## note-002 — Python: Conditions and boundaries

An if/elif/else chain selects the first branch whose condition is true. Branch order matters when ranges overlap. Write boundaries explicitly and test values immediately below, at, and above each boundary. Equality uses ==; assignment uses =. Indentation defines the blocks. A final else handles values that did not match earlier conditions.

Example:
```python
mark = 75
if mark >= 90:
    grade = "A"
elif mark >= 75:
    grade = "B"
else:
    grade = "C"
print(grade)
```

Expected output:
```text
B
```

How it works: 75 does not satisfy mark >= 90. It satisfies mark >= 75, so grade becomes B; the remaining else is skipped.

Common mistake: Checking mark >= 75 before mark >= 90 would also capture marks above 90 and assign the wrong grade.

Tamil: if/elif வரிசையில் முதலில் உண்மையாகும் condition மட்டும் செயல்படும். 75 என்பது >= 75-க்குள் வரும்; எனவே B கிடைக்கும். எல்லை மதிப்புகளையும் சோதிக்க வேண்டும்.

Thenglish: if/elif-la first true condition mattum execute aagum. 75-ku >= 75 true; B varum. Boundary values-ai test pannu.


## note-003 — Python: Loops and inclusive sums

A for loop visits each item of an iterable. range(start, stop) includes start but excludes stop. To sum integers from 1 through n, use range(1, n + 1). Initialize an accumulator before entering the loop and update it once per item. This loop takes O(n) time and O(1) extra space for nonnegative n; an arithmetic formula is another option when only this sum is needed.

Example:
```python
n = 5
total = 0
for number in range(1, n + 1):
    total += number
print(total)
```

Expected output:
```text
15
```

How it works: The loop adds 1, 2, 3, 4, and 5. The accumulator changes to 1, 3, 6, 10, then 15. For n = 0 it remains 0.

Common mistake: range(1, n) omits n. Resetting total inside the loop loses the accumulated sum.

Tamil: range-இல் stop சேராது. 1 முதல் n வரை சேர்க்க range(1, n + 1) வேண்டும். total-ஐ loop-க்கு வெளியே தொடங்க வேண்டும்.

Thenglish: range-la stop include aagaadhu. 1-lendhu n varaikkum add panna range(1, n + 1) use pannu. total-ai loop veliya initialize pannu.


## note-004 — Python: Functions and return values

A function packages reusable behavior. Parameters receive values supplied by a caller. return sends a result back and ends the current function call; print only writes output. A function without an executed return value returns None. Returning data makes a calculation easier to reuse and test. Keep printing outside a calculation function unless displaying information is its explicit responsibility.

Example:
```python
def rectangle_area(width, height):
    return width * height

area = rectangle_area(4, 3)
print(area + 2)
```

Expected output:
```text
14
```

How it works: The arguments 4 and 3 bind to width and height. The function returns 12. The caller stores 12, adds 2, and prints 14.

Common mistake: Replacing return with print would leave area as None, so area + 2 would fail.

Tamil: return முடிவை caller-க்கு அனுப்பும்; print திரையில் மட்டும் காட்டும். இந்த function 12-ஐத் தருகிறது; அதனுடன் 2 சேர்த்தால் 14.

Thenglish: return result-ai caller-kku anuppum; print screen-la mattum kaattum. Function 12 return pannum; adhodu 2 add panna 14.


## note-005 — Python: Lists, aliasing and shallow copies

A list is an ordered mutable sequence. Assigning one list variable to another does not copy the list; both names refer to the same object. list.copy() creates a new outer list. It is a shallow copy, so nested mutable objects are still shared. Use indexing only within valid bounds. Decide deliberately whether a function should mutate an input list or return a separate result.

Example:
```python
original = [1, 2]
alias = original
copy = original.copy()
alias.append(3)
print(original)
print(copy)
```

Expected output:
```text
[1, 2, 3]
[1, 2]
```

How it works: alias and original refer to one list, so appending through alias changes original. copy is a separate outer list and keeps its two items.

Common mistake: A shallow copy does not recursively copy nested lists. Do not promise full independence for nested objects.

Tamil: alias மற்றும் original ஒரே list-ஐக் குறிக்கும். copy() புதிய வெளிப்புற list உருவாக்கும்; உள்ளே nested list இருந்தால் அது இன்னும் பகிரப்படும்.

Thenglish: alias-um original-um same list. copy() pudhu outer list create pannum; nested lists irundha avai innum share aagum.


## note-006 — JavaScript: Declarations and block scope

let and const are block-scoped declarations. Use const when the binding should not be reassigned and let when reassignment is needed. const does not freeze an object or array: its contents can still change. A variable declared in a nested block can have the same name as an outer variable, but this shadowing creates a separate binding and should be used carefully.

Example:
```javascript
const values = [1];
values.push(2);
let count = 3;
{
  let count = 9;
  console.log(count);
}
console.log(count);
console.log(values.join(","));
```

Expected output:
```text
9
3
1,2
```

How it works: The inner count is 9 only inside the block. The outer count stays 3. The const array binding remains unchanged while push modifies the array contents.

Common mistake: const prevents rebinding, not mutation of the referenced object.

Tamil: const என்பது பெயருக்கு வேறு value assign செய்வதைத் தடுக்கும்; array உள்ளடக்கத்தை மாற்றலாம். Block-க்குள் உள்ள count தனியான variable.

Thenglish: const binding-ai reassign panna mudiyaadhu; array contents-ai change pannalaam. Inner block count separate variable.


## note-007 — JavaScript: Strict equality and conversion

Strict equality, ===, compares without converting a string into a number. Loose equality, ==, can convert types before comparison and is harder for beginners to predict. Convert user input deliberately, validate it, and then compare values of the intended type. Number() can produce NaN for invalid numeric input; Number.isNaN checks that condition. Empty strings need separate validation when they should not count as zero.

Example:
```javascript
const text = "5";
console.log(text === 5);
const value = Number(text);
console.log(value === 5);
console.log(Number.isNaN(Number("hello")));
```

Expected output:
```text
false
true
true
```

How it works: The string and number differ under ===. Number converts the valid string to 5. Converting hello produces NaN, detected by Number.isNaN.

Common mistake: NaN === NaN is false. Use Number.isNaN for a value that may be NaN.

Tamil: === தானாக type conversion செய்யாது. "5" மற்றும் 5 வேறு. Number("5") செய்தபின் numeric comparison செய்யலாம்; தவறான conversion-ஐ Number.isNaN மூலம் சோதிக்கலாம்.

Thenglish: === automatic type conversion pannaadhu. "5"-um 5-um different. Number() convert pannitu compare pannu; invalid result-ku Number.isNaN use pannu.


## note-008 — JavaScript: Array map and filter

filter creates an array containing values whose predicate is truthy. map creates an array of transformed results. Neither method directly changes the original array structure, though a callback can still mutate referenced objects. For a simple numeric transformation, keep callbacks pure. A filter followed by map makes the selection and transformation steps clear and takes linear time in the input length.

Example:
```javascript
const numbers = [1, 2, 3, 4];
const result = numbers.filter(n => n % 2 === 0).map(n => n * n);
console.log(result.join(","));
console.log(numbers.join(","));
```

Expected output:
```text
4,16
1,2,3,4
```

How it works: filter retains 2 and 4. map squares them to 4 and 16. The original numeric array remains unchanged.

Common mistake: With an arrow-function block body, use return explicitly; n => { n * n; } returns undefined.

Tamil: filter condition-க்கு பொருந்தும் items-ஐத் தேர்வு செய்கிறது. map ஒவ்வொரு item-ஐ மாற்றுகிறது. இங்கு 2, 4 தேர்வாகி 4, 16 ஆகின்றன.

Thenglish: filter matching items-ai select pannum; map transform pannum. Inga 2, 4 select aagi square pannumbodhu 4, 16 varum.


## note-009 — JavaScript: Promises and async await

An async function always returns a Promise. await pauses that async function until the awaited value settles; it does not block the whole JavaScript runtime. A rejected awaited Promise throws inside the async function, so use try/catch when recovery is needed. Starting independent operations before awaiting them can allow concurrency; awaiting each operation immediately can serialize the work.

Example:
```javascript
async function double(value) {
  return value * 2;
}
async function main() {
  const result = await double(4);
  console.log(result);
}
main().catch(error => { console.error(error); process.exitCode = 1; });
```

Expected output:
```text
8
```

How it works: double returns a Promise fulfilled with 8. await obtains that value before console.log runs. The final catch handles a rejected main Promise in this Node.js example.

Common mistake: Calling an async function without await gives a Promise, not its fulfilled value.

Tamil: async function Promise-ஐத் தரும். await அதன் முடிவுக்காக அந்த function-ஐ மட்டும் காத்திருக்கச் செய்கிறது; முழு runtime-ஐ block செய்யாது.

Thenglish: async function Promise return pannum. await andha function-ai result varum varaikkum pause pannum; whole runtime block aagaadhu.


## note-010 — JavaScript: Closures and private state

A closure is a function together with access to its lexical environment. An inner function can continue to use an outer function variable after the outer call has returned. Each factory call can create a separate environment. Closures are useful for callbacks and encapsulated state. The variable is retained, not merely a frozen snapshot of its initial value.

Example:
```javascript
function makeCounter() {
  let count = 0;
  return () => ++count;
}
const first = makeCounter();
const second = makeCounter();
console.log(first());
console.log(first());
console.log(second());
```

Expected output:
```text
1
2
1
```

How it works: first retains one count and increments it twice. second was created by another call and retains a different count starting at zero.

Common mistake: Two closures from different factory calls do not automatically share the same local state.

Tamil: Closure வெளிப்புற function-இன் variable-ஐ தொடர்ந்து அணுக உதவும். ஒவ்வொரு makeCounter() call-க்கும் தனி count இருப்பதால் முடிவு 1, 2, 1.

Thenglish: Closure outer variable-ai later-um access panna help pannum. Ovvoru makeCounter() call-kum separate count; output 1, 2, 1.


## note-011 — C: Integer and floating division

In C, dividing two integers performs integer division, discarding the fractional part toward zero. Converting an operand to double before division produces floating-point division. The type of the receiving variable alone does not change how the right-hand expression is evaluated. printf format specifiers must match the supplied argument types. Check a divisor before division because zero is not a valid integer divisor.

Example:
```c
#include <stdio.h>
int main(void) {
    int a = 7, b = 2;
    printf("%d\n", a / b);
    printf("%.1f\n", (double)a / b);
    printf("%d\n", -7 / 2);
    return 0;
}
```

Expected output:
```text
3
3.5
-3
```

How it works: a / b uses integer operands and gives 3. The cast makes the next division floating point and gives 3.5. Negative integer division truncates toward zero, giving -3.

Common mistake: double result = a / b still performs integer division first when a and b are integers.

Tamil: C-இல் integer division பூஜ்ஜியத்தை நோக்கி truncate செய்யும். Floating result வேண்டுமெனில் வகுக்கும் முன் operand-ஐ double ஆக மாற்ற வேண்டும்.

Thenglish: C integer division zero direction-la truncate pannum. Decimal answer venumna divide panradhukku munnaadi operand-ai double-aa cast pannu.


## note-012 — C: Array bounds and traversal

An array stores a fixed number of elements of one type. For an array of length n, valid indices run from zero through n - 1. Access outside that range is undefined behavior. When the array object is directly in scope, sizeof array / sizeof array[0] computes its element count. This expression does not determine an array length from a function parameter, where the parameter is adjusted to a pointer.

Example:
```c
#include <stdio.h>
int main(void) {
    int values[] = {2, 4, 6};
    size_t n = sizeof values / sizeof values[0];
    int sum = 0;
    for (size_t i = 0; i < n; ++i) { sum += values[i]; }
    printf("%d\n", sum);
    return 0;
}
```

Expected output:
```text
12
```

How it works: The element count is 3. Indices 0, 1, and 2 contribute 2, 4, and 6. The i < n condition prevents an access at index 3.

Common mistake: i <= n accesses one element beyond the array. Pass a separate length to functions that receive array data.

Tamil: n items உள்ள array-இன் valid index 0 முதல் n-1 வரை. i < n வேண்டும்; i <= n பயன்படுத்தினால் எல்லைக்கு வெளியே access ஆகும்.

Thenglish: n items array-ku index 0-lendhu n-1. i < n use pannu; i <= n potta out-of-bounds access aagum.


## note-013 — C: Pointers and modifying caller data

A pointer stores an address. The & operator obtains an object address and unary * accesses the pointed-to object. C passes arguments by value, including pointer arguments. Passing a pointer value allows a function to change the pointed-to caller object. Dereference only valid pointers whose objects are still alive. A null check prevents one error category but does not prove that every non-null pointer is valid.

Example:
```c
#include <stdio.h>
void increment(int *value) {
    if (value != NULL) { ++*value; }
}
int main(void) {
    int count = 4;
    increment(&count);
    printf("%d\n", count);
    return 0;
}
```

Expected output:
```text
5
```

How it works: The caller passes the address of count. The function receives a copy of that address and increments the original integer through it.

Common mistake: C does not become pass-by-reference just because a pointer is passed; the pointer itself is passed by value.

Tamil: Pointer முகவரியை வைத்திருக்கும். &count அதன் முகவரியைத் தரும்; *value மூலம் அசல் count மாறும். Pointer argument-உம் value ஆகவே pass ஆகிறது.

Thenglish: Pointer address store pannum. &count address tharum; *value use panni original count-ai change pannalaam. Pointer-um pass-by-value dhaan.


## note-014 — C: Strings and null termination

A C string is a sequence of characters terminated by a null character, written \0. Storage must include room for this terminator. strlen counts characters before the terminator, while sizeof a directly visible array counts its entire storage in bytes. strlen requires a valid terminated string. Do not use it on arbitrary uninitialized buffers. Avoid writing through a pointer to a string literal.

Example:
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    char name[] = "Ada";
    printf("%zu\n", strlen(name));
    printf("%zu\n", sizeof name);
    return 0;
}
```

Expected output:
```text
3
4
```

How it works: The array holds A, d, a, and the null terminator. strlen reports three characters; sizeof reports four bytes of array storage.

Common mistake: A three-byte array cannot hold the complete terminated string Ada. Reserve an additional byte.

Tamil: C string முடிவில் \0 இருக்கும். "Ada"-க்கு 3 எழுத்துகள் இருந்தாலும் terminator உட்பட 4 bytes தேவை. strlen 3; sizeof name 4.

Thenglish: C string end-la \0 irukkum. Ada-ku 3 characters plus terminator serthu 4 bytes venum. strlen 3; sizeof name 4.


## note-015 — C: Dynamic allocation and cleanup

malloc requests dynamically allocated storage and returns a pointer or NULL on failure. Check the result before use. The contents are initially uninitialized. Initialize elements before reading them, and call free exactly once when the allocation is no longer needed. After free, the former pointer must not be dereferenced. For externally supplied sizes, check that the requested byte count does not overflow.

Example:
```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    size_t n = 3;
    int *items = malloc(n * sizeof *items);
    if (items == NULL) { return 1; }
    for (size_t i = 0; i < n; ++i) { items[i] = (int)i + 1; }
    printf("%d\n", items[0] + items[1] + items[2]);
    free(items);
    return 0;
}
```

Expected output:
```text
6
```

How it works: The program allocates space for three integers, checks success, writes 1, 2, and 3, prints their sum, and releases the allocation.

Common mistake: Do not read malloc storage before initialization, free it twice, or access it after free.

Tamil: malloc storage ஒதுக்கும்; failure வந்தால் NULL கிடைக்கும். முதலில் சோதித்து values எழுத வேண்டும். வேலை முடிந்ததும் free செய்ய வேண்டும்; பிறகு access கூடாது.

Thenglish: malloc memory allocate pannum; NULL check pannu. Values initialize pannitu use pannu. Mudinja free pannu; adhukku approm access panna koodaadhu.


## note-016 — C++: Vectors and safe iteration

std::vector is a dynamic sequence that owns its elements and manages storage automatically. push_back appends an element. A range-based for loop is convenient when an index is unnecessary. vector::at performs bounds checking and throws on an invalid index; operator[] does not perform that check. Operations that reallocate vector storage can invalidate existing pointers, references, and iterators to elements.

Example:
```cpp
#include <iostream>
#include <vector>
int main() {
    std::vector<int> values{2, 4};
    values.push_back(6);
    int sum = 0;
    for (int value : values) { sum += value; }
    std::cout << sum << "\n";
}
```

Expected output:
```text
12
```

How it works: push_back extends the vector to 2, 4, 6. The range loop reads each integer by value and accumulates a sum of 12.

Common mistake: Do not keep using an old element reference after a vector operation that reallocated storage.

Tamil: vector அளவை மாற்றிக்கொள்ளும் sequence. push_back item சேர்க்கும். Storage reallocate ஆனால் பழைய element reference செல்லாததாகலாம்.

Thenglish: vector size grow aagum; push_back item add pannum. Reallocation nadandha old references invalid aagalaam.


## note-017 — C++: Value and reference parameters

A value parameter is a separate object initialized from the argument. A reference parameter aliases the caller object, allowing changes to reach the caller. A const reference can provide read-only access without copying a large object. Choose the parameter form based on whether mutation is intended and whether copying is inexpensive. A reference must not outlive the object it refers to.

Example:
```cpp
#include <iostream>
void by_value(int x) { ++x; }
void by_reference(int& x) { ++x; }
int main() {
    int value = 3;
    by_value(value);
    std::cout << value << "\n";
    by_reference(value);
    std::cout << value << "\n";
}
```

Expected output:
```text
3
4
```

How it works: by_value increments only its own copy, leaving value at 3. by_reference aliases value and increments the caller object to 4.

Common mistake: Do not return a reference to a local variable that is destroyed when the function ends.

Tamil: Value parameter copy-ஐ மாற்றும். Reference parameter caller variable-ஐ மாற்றும். Function local variable-க்கு reference return செய்யக்கூடாது.

Thenglish: Value parameter copy-ai mattum change pannum. Reference parameter caller variable-ai change pannum. Local variable reference-ai return pannaadhe.


## note-018 — C++: Sorting and binary search

std::sort rearranges a random-access range into order. std::binary_search checks whether a value occurs in an appropriately ordered range using the same ordering relation. Sorting a vector first enables repeated logarithmic-comparison searches. Sorting costs O(n log n) comparisons; a single linear scan can be more appropriate if only one membership query is needed. The algorithm does not automatically sort its input.

Example:
```cpp
#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> values{7, 1, 4};
    std::sort(values.begin(), values.end());
    std::cout << std::boolalpha << std::binary_search(values.begin(), values.end(), 4) << "\n";
    std::cout << std::binary_search(values.begin(), values.end(), 2) << "\n";
}
```

Expected output:
```text
true
false
```

How it works: Sorting produces 1, 4, 7. Searching this ordered vector finds 4 and does not find 2.

Common mistake: Using binary_search on arbitrary unsorted input violates its ordering requirements.

Tamil: Binary search-க்கு சரியான வரிசையில் உள்ள data தேவை. sort செய்தபின் 1, 4, 7 கிடைக்கும்; 4 உள்ளது, 2 இல்லை.

Thenglish: Binary search-ku ordered data venum. sort pannina 1, 4, 7; 4 irukku, 2 illa.


## note-019 — C++: Classes and encapsulation

A class combines data and operations. Private members cannot be accessed directly by ordinary outside code, allowing public methods to control updates. A constructor initializes each new object. const on a member function means that it does not modify ordinary data members through that object. Encapsulation supports invariants, but declaring data private does not itself guarantee that every method preserves them.

Example:
```cpp
#include <iostream>
class Counter {
    int value_;
public:
    explicit Counter(int start) : value_(start) {}
    void increment() { ++value_; }
    int value() const { return value_; }
};
int main() {
    Counter count(2);
    count.increment();
    std::cout << count.value() << "\n";
}
```

Expected output:
```text
3
```

How it works: The constructor initializes value_ to 2. increment changes it to 3. The public read-only accessor returns the stored value.

Common mistake: Class members are private by default in C++; a public section is needed for operations intended for callers.

Tamil: Class data மற்றும் functions-ஐ சேர்க்கிறது. Private data-ஐ public methods வழியாக மாற்றலாம். Constructor தொடக்க value-ஐ அமைக்கிறது.

Thenglish: Class data-um functions-um group pannum. Private data-ai public methods moolama change pannalaam. Constructor starting value set pannum.


## note-020 — C++: RAII and unique ownership

RAII connects a resource lifetime to an object lifetime: the destructor releases the resource. std::unique_ptr represents exclusive ownership of a dynamically allocated object. It cannot be copied but can be moved, transferring ownership. std::make_unique constructs the managed object. Automatic cleanup reduces leaks, while borrowed raw pointers and references still require lifetime care.

Example:
```cpp
#include <iostream>
#include <memory>
#include <utility>
int main() {
    auto first = std::make_unique<int>(8);
    auto second = std::move(first);
    std::cout << std::boolalpha << (first == nullptr) << "\n";
    std::cout << *second << "\n";
}
```

Expected output:
```text
true
8
```

How it works: Moving transfers ownership to second and leaves first empty. second still owns the integer 8 and automatically deletes it when its scope ends.

Common mistake: Do not dereference first after the move; it no longer owns an object.

Tamil: unique_ptr ஒரு object-க்கு தனி ownership தரும். move செய்தால் ownership second-க்கு போகும்; first காலியாகும். Scope முடிவில் cleanup தானாக நடக்கும்.

Thenglish: unique_ptr exclusive owner. move pannina ownership second-kku pogum; first empty. Scope end-la cleanup automatic.


## note-021 — Java: Primitives and integer division

Java primitive numeric types include int and double. Division of two int values performs integer division, truncating toward zero. Casting an operand to double before division produces a floating-point calculation. Casting the already computed integer quotient cannot restore the lost fractional part. Integer arithmetic can overflow; choosing a wider type or explicit checked operations depends on the required range.

Example:
```java
public class Main {
    public static void main(String[] args) {
        int a = 7, b = 2;
        System.out.println(a / b);
        System.out.println((double) a / b);
    }
}
```

Expected output:
```text
3
3.5
```

How it works: The first expression uses two integers and yields 3. The second casts a before division, so the quotient is 3.5.

Common mistake: (double) (a / b) converts 3 to 3.0 after integer division; it does not produce 3.5.

Tamil: Java-வில் இரண்டு int values-ஐ வகுத்தால் integer result வரும். வகுக்கும் முன் ஒரு operand-ஐ double ஆக்கினால் 3.5 கிடைக்கும்.

Thenglish: Rendu int values divide pannina integer result. Division-ku munnaadi oru operand-ai double cast pannina 3.5 varum.


## note-022 — Java: String equality and immutability

String objects are immutable: operations such as toUpperCase return a string rather than changing the existing object. Use equals to compare string content. The == operator compares reference identity for objects. String interning can make == appear to work for some literals, which is not a reliable content comparison strategy. For a possibly null variable, a known non-null literal can be the equals receiver.

Example:
```java
public class Main {
    public static void main(String[] args) {
        String a = new String("code");
        String b = new String("code");
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println(a.toUpperCase());
        System.out.println(a);
    }
}
```

Expected output:
```text
false
true
CODE
code
```

How it works: The two new objects have different identities but equal content. toUpperCase returns CODE; a still refers to the original lowercase content.

Common mistake: Do not use == as the general test for equal string content.

Tamil: String content ஒப்பிட equals வேண்டும்; == object reference-ஐ ஒப்பிடும். String immutable என்பதால் toUpperCase அசல் value-ஐ மாற்றாது.

Thenglish: String content compare panna equals use pannu. == reference compare pannum. toUpperCase original string-ai maathaadhu.


## note-023 — Java: Classes and constructors

A class defines the structure and behavior of objects. Instance fields belong to each object. A constructor has the class name and no return type; it initializes a new instance. Private fields can be exposed through controlled methods. this refers to the current object and helps distinguish a field from a parameter with the same name. Static fields instead belong to the class.

Example:
```java
public class Main {
    static class Student {
        private final String name;
        Student(String name) { this.name = name; }
        String greeting() { return "Hello, " + name; }
    }
    public static void main(String[] args) {
        Student student = new Student("Priyan");
        System.out.println(student.greeting());
    }
}
```

Expected output:
```text
Hello, Priyan
```

How it works: new creates a Student and calls the constructor. this.name receives the supplied name. greeting reads that object field and returns the greeting.

Common mistake: Writing a return type on a constructor-like declaration makes it a method instead of a constructor.

Tamil: Constructor புதிய object-ஐ initialize செய்கிறது; return type கிடையாது. this.name field-ஐக் குறிக்கும்; name parameter-ஐக் குறிக்கும்.

Thenglish: Constructor new object initialize pannum; return type illa. this.name field; name parameter.


## note-024 — Java: ArrayList and generic types

ArrayList is a resizable list. A generic type argument such as Integer expresses which element type is accepted and supports compile-time checking. Primitive int values are boxed as Integer when added. get uses a zero-based index; size gives the current element count. An enhanced for loop is convenient for reading elements. Removing elements structurally inside that loop needs a suitable iterator or another deliberate strategy.

Example:
```java
import java.util.ArrayList;
public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> values = new ArrayList<>();
        values.add(3);
        values.add(5);
        int total = 0;
        for (int value : values) { total += value; }
        System.out.println(total);
        System.out.println(values.size());
    }
}
```

Expected output:
```text
8
2
```

How it works: The list receives two boxed integers. Iteration unboxes them for addition, giving 8. size reports two elements.

Common mistake: ArrayList<int> is invalid; Java generic type arguments must be reference types such as Integer.

Tamil: ArrayList அளவை வளர்த்துக்கொள்ளலாம். Generic type-க்கு int அல்ல Integer வேண்டும். size() தற்போதைய item எண்ணிக்கையைத் தரும்.

Thenglish: ArrayList grow aagum. Generic type-la int use panna mudiyaadhu; Integer venum. size() item count tharum.


## note-025 — Java: Exception handling

An exception interrupts normal execution until a matching handler is found. Use try/catch around operations where a known failure can be handled meaningfully. Catch a specific exception rather than hiding every failure. Integer.parseInt converts suitable decimal text and throws NumberFormatException for invalid input or values outside the int range. Report or recover from the problem explicitly instead of returning a fabricated successful result.

Example:
```java
public class Main {
    public static void main(String[] args) {
        try {
            int value = Integer.parseInt("12x");
            System.out.println(value);
        } catch (NumberFormatException error) {
            System.out.println("Invalid integer");
        }
    }
}
```

Expected output:
```text
Invalid integer
```

How it works: 12x is not a valid integer representation. parseInt throws, the print inside try is skipped, and the matching catch prints the message.

Common mistake: An empty catch block can hide a real error and make later behavior confusing.

Tamil: parseInt-க்கு தவறான text கொடுத்தால் NumberFormatException வரும். Specific catch மூலம் அதை கையாள வேண்டும்; error-ஐ மறைக்கக்கூடாது.

Thenglish: parseInt-ku invalid text kudutha NumberFormatException varum. Specific catch-la handle pannu; silent-aa ignore pannaadhe.


## note-026 — TypeScript: Type annotations and inference

TypeScript adds static checking to JavaScript. An annotation specifies an intended type; inference often determines it from an initializer. A type error is a development-time diagnostic, not runtime validation of external data. Type information is generally erased when compiling to JavaScript. Keep checks enabled and validate untrusted data at runtime where it enters the program.

Example:
```typescript
const price: number = 20;
const quantity = 3;
const total: number = price * quantity;
console.log(total);
```

Expected output:
```text
60
```

How it works: price is annotated as number and quantity is inferred as number. Their product has numeric type and evaluates to 60.

Common mistake: A type annotation does not convert a string to a number or validate a network response at runtime.

Tamil: TypeScript type annotation compile நேரத்தில் உதவும்; runtime data-ஐ தானாக validate செய்யாது. number annotation string-ஐ number ஆக மாற்றாது.

Thenglish: Type annotation compile-time check-ku help pannum; runtime validation illa. number annotation string-ai convert pannaadhu.


## note-027 — TypeScript: Union types and narrowing

A union allows values from more than one type. Before using an operation available on only one member, narrow the union with a runtime condition such as typeof. TypeScript uses that condition to understand which operations are safe in each branch. Avoid broad type assertions that merely silence the checker without checking the actual value.

Example:
```typescript
function describe(value: string | number): string {
  if (typeof value === "string") {
    return value.toUpperCase();
  }
  return value.toFixed(1);
}
console.log(describe("hello"));
console.log(describe(4));
```

Expected output:
```text
HELLO
4.0
```

How it works: The string branch can call toUpperCase. After that branch returns, the remaining value is a number and can call toFixed.

Common mistake: Calling value.toUpperCase before narrowing fails because numbers do not provide that method.

Tamil: Union type-இல் பல type values வரலாம். typeof சோதனை மூலம் narrow செய்தபின் அந்த type-க்கான method பயன்படுத்தலாம்.

Thenglish: Union-la multiple types varalaam. typeof check panni narrow pannitu matching method use pannu.


## note-028 — TypeScript: Object types and optional fields

An interface describes an object shape. An optional property may be absent, so code must handle the missing case. The nullish coalescing operator ?? supplies a default only for null or undefined and preserves valid false, zero, and empty-string values. Static shape checking does not by itself guarantee that external JSON follows an interface.

Example:
```typescript
interface Student { name: string; score?: number; }
function report(student: Student): string {
  return `${student.name}: ${student.score ?? "not graded"}`;
}
console.log(report({ name: "Asha", score: 0 }));
console.log(report({ name: "Ravi" }));
```

Expected output:
```text
Asha: 0
Ravi: not graded
```

How it works: The zero score is kept because zero is not null or undefined. The missing score is undefined, so the fallback text appears.

Common mistake: Using || for this fallback would incorrectly replace a valid score of zero.

Tamil: Optional field இல்லாமல் இருக்கலாம். ?? என்பது null அல்லது undefined வந்தால் மட்டும் default தரும்; 0 போன்ற valid value-ஐ வைத்திருக்கும்.

Thenglish: Optional field missing aagalaam. ?? null/undefined-ku mattum default tharum; 0-ai replace pannaadhu.


## note-029 — TypeScript: Generic functions

A generic function expresses a relationship between input and output types without replacing them with any. A type parameter is inferred from each call or supplied explicitly. Reading the first item of an array may return undefined when the array is empty, so the return type should represent that possibility. Generics improve static precision but do not manufacture missing runtime values.

Example:
```typescript
function first<T>(items: T[]): T | undefined {
  return items[0];
}
console.log(first<number>([8, 9]));
console.log(first<string>([]));
```

Expected output:
```text
8
undefined
```

How it works: For the numeric call, T is number and the first item is 8. For the empty string array there is no first item, so the result is undefined.

Common mistake: Promising return type T for an unrestricted empty array hides an actual missing-value case.

Tamil: Generic input/output type தொடர்பை பாதுகாக்கும். Empty array-க்கு முதல் item இல்லை; எனவே T | undefined return type சரியானது.

Thenglish: Generic input-output type relation maintain pannum. Empty array first item undefined; return type T | undefined venum.


## note-030 — TypeScript: Unknown values and runtime guards

unknown can hold any value but requires checking before type-specific use. This makes it useful at trust boundaries. A user-defined type guard returns a type predicate and must genuinely verify the properties it promises. Check for null because typeof null is object. A guard that merely returns true misleads the checker and provides no runtime safety.

Example:
```typescript
function hasName(value: unknown): value is { name: string } {
  return typeof value === "object" && value !== null
    && "name" in value && typeof value.name === "string";
}
function greet(value: unknown): string {
  return hasName(value) ? `Hi ${value.name}` : "Invalid user";
}
console.log(greet({ name: "Priyan" }));
console.log(greet(null));
```

Expected output:
```text
Hi Priyan
Invalid user
```

How it works: The object passes the object, null, property, and string checks. null fails before property access, so greet safely returns Invalid user.

Common mistake: A type assertion such as value as User is not a substitute for runtime validation.

Tamil: unknown value-ஐ பயன்படுத்தும் முன் சோதிக்க வேண்டும். typeof null என்பது object; அதனால் null-ஐ தனியாக விலக்க வேண்டும். Type assertion validation அல்ல.

Thenglish: unknown use panradhukku munnaadi check pannu. typeof null object dhaan; null check separate-aa venum. Type assertion validation kedaiyaadhu.


## note-031 — SQL: SELECT filtering and ordering

SELECT retrieves columns from matching rows. WHERE filters rows before the final result is returned. ORDER BY makes the requested ordering explicit; without it, do not rely on a particular row order. Use additional ordering columns to resolve ties where determinism matters. SQL examples in this dataset use SQLite and include their own setup so they can be run independently.

Example:
```sql
CREATE TABLE students (name TEXT, mark INTEGER);
INSERT INTO students VALUES ('Asha', 80), ('Ravi', 65), ('Meena', 90);
SELECT name, mark FROM students WHERE mark >= 80 ORDER BY mark DESC, name ASC;
```

Expected output:
```text
Meena|90
Asha|80
```

How it works: The WHERE condition removes Ravi. ORDER BY puts 90 before 80; the name column supplies a tie-breaker if equal marks occur.

Common mistake: A result that happens to look sorted without ORDER BY does not establish a guaranteed order.

Tamil: WHERE matching rows-ஐ தேர்வு செய்யும். ORDER BY வரிசையை உறுதி செய்யும். இங்கு 80 மற்றும் அதற்கு மேல் marks உள்ளவர்கள் மட்டும் வருவார்கள்.

Thenglish: WHERE rows filter pannum; ORDER BY order set pannum. Inga mark >= 80 students mattum varuvaanga.


## note-032 — SQL: NULL and missing values

NULL represents missing or unknown information. Ordinary equality comparisons with NULL evaluate to unknown rather than true. Use IS NULL or IS NOT NULL to test missingness. WHERE retains rows only when its condition is true. COALESCE returns the first non-NULL argument and can provide display defaults without modifying stored data.

Example:
```sql
CREATE TABLE students (name TEXT, email TEXT);
INSERT INTO students VALUES ('Asha', NULL), ('Ravi', 'ravi@example.test');
SELECT name, COALESCE(email, 'missing') FROM students WHERE email IS NULL ORDER BY name;
```

Expected output:
```text
Asha|missing
```

How it works: Asha has a NULL email and matches IS NULL. COALESCE displays missing. Ravi has an email and is filtered out.

Common mistake: email = NULL does not select missing emails; use email IS NULL.

Tamil: NULL missing அல்லது unknown value-ஐக் குறிக்கும். அதை = NULL மூலம் சோதிக்கக்கூடாது; IS NULL வேண்டும். COALESCE display default தரலாம்.

Thenglish: NULL-na missing/unknown. = NULL use pannaadhe; IS NULL use pannu. COALESCE default display panna help pannum.


## note-033 — SQL: Grouping and aggregate filters

GROUP BY collects rows into groups for aggregate calculations such as COUNT, SUM, and AVG. WHERE filters input rows before grouping; HAVING filters grouped results. COUNT(*) counts rows, while COUNT(column) excludes NULL values in that column. Select grouping columns or appropriate aggregates so that each output value is meaningful for its group.

Example:
```sql
CREATE TABLE marks (department TEXT, score INTEGER);
INSERT INTO marks VALUES ('IT', 80), ('IT', 90), ('ECE', 70);
SELECT department, COUNT(*), AVG(score) FROM marks GROUP BY department HAVING COUNT(*) >= 2 ORDER BY department;
```

Expected output:
```text
IT|2|85.0
```

How it works: IT forms a two-row group with average 85. ECE forms a one-row group and is removed by HAVING.

Common mistake: Use HAVING for a condition on COUNT(*); WHERE is evaluated before those grouped counts exist.

Tamil: GROUP BY rows-ஐ groups ஆக்கும். WHERE grouping-க்கு முன் filter செய்யும்; HAVING group result-ஐ filter செய்யும். IT average 85.

Thenglish: GROUP BY groups create pannum. WHERE grouping-ku munnaadi; HAVING grouping-ku approm filter pannum. IT average 85.


## note-034 — SQL: LEFT JOIN and unmatched rows

A LEFT JOIN preserves every row from its left input and adds matching right-side data. When no right row matches, right-side columns are NULL. Join using the intended key relationship; duplicate matching keys can produce multiple result rows. A right-table condition placed in WHERE can remove NULL-extended rows, changing the result from the intended outer-join behavior.

Example:
```sql
CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE submissions (student_id INTEGER, title TEXT);
INSERT INTO students VALUES (1, 'Asha'), (2, 'Ravi');
INSERT INTO submissions VALUES (1, 'Loops');
SELECT s.name, COALESCE(p.title, 'none') FROM students AS s LEFT JOIN submissions AS p ON s.id = p.student_id ORDER BY s.id;
```

Expected output:
```text
Asha|Loops
Ravi|none
```

How it works: Asha matches the submission. Ravi has none, but the left join retains his row and COALESCE displays none for the missing title.

Common mistake: Do not assume a join produces one row per student if the right table can contain several submissions per student.

Tamil: LEFT JOIN இடது table-இன் அனைத்து rows-ஐ வைத்திருக்கும். Match இல்லாவிட்டால் வலது columns NULL. பல matches இருந்தால் பல output rows வரும்.

Thenglish: LEFT JOIN left table rows ellam retain pannum. Match illa-na right columns NULL. Multiple matches-na multiple rows varum.


## note-035 — SQL: Transactions and rollback

A transaction groups changes into a unit that can be committed or rolled back. COMMIT makes successful changes persistent; ROLLBACK cancels uncommitted changes in the transaction. Application code must still validate business conditions and handle errors. A transaction does not automatically prove that the intended update was correct. This example uses simple inventory data and intentionally rolls back a change.

Example:
```sql
CREATE TABLE stock (id INTEGER PRIMARY KEY, quantity INTEGER);
INSERT INTO stock VALUES (1, 10);
BEGIN TRANSACTION;
UPDATE stock SET quantity = quantity - 2 WHERE id = 1;
ROLLBACK;
SELECT quantity FROM stock WHERE id = 1;
```

Expected output:
```text
10
```

How it works: The update temporarily changes the quantity to 8. ROLLBACK cancels that transaction, restoring the previously committed quantity 10.

Common mistake: Do not tell a user that a change was saved before the transaction has committed successfully.

Tamil: Transaction changes-ஐ ஒன்றாக commit அல்லது rollback செய்யலாம். இங்கு 10-இல் 2 குறைத்தாலும் rollback காரணமாக மீண்டும் 10 இருக்கும்.

Thenglish: Transaction changes-ai commit illa rollback pannalaam. Inga 2 reduce pannitu rollback panrom; quantity 10-aa irukkum.


## note-036 — HTML/CSS: Semantic page structure

HTML describes document structure and meaning. Use a real heading hierarchy and semantic elements such as header, nav, main, and footer where their meaning fits. A link navigates to a resource or location; a button triggers an action. Include a descriptive page title and language attribute. Semantic HTML gives browsers and assistive technology useful information, but accessibility also depends on content and interaction quality.

Example:
```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Study Notes</title></head>
<body>
<header><h1>Study Notes</h1></header>
<nav aria-label="Main"><a href="#loops">Loops</a></nav>
<main><section id="loops"><h2>Loops</h2><p>A loop repeats work.</p></section></main>
<footer><p>Practice daily.</p></footer>
</body></html>
```

How it works: The page has one main content area and a section headed Loops. The navigation link targets that section ID. This is a browser document, not a console program.

Common mistake: Do not replace every element with a div or choose heading levels solely for their default visual size.

Tamil: HTML structure மற்றும் meaning தருகிறது. Navigation-க்கு link; action-க்கு button. Heading levels content வரிசைப்படி இருக்க வேண்டும்.

Thenglish: HTML structure-um meaning-um tharum. Navigate panna link; action panna button. Heading order content hierarchy-ku match aaganum.


## note-037 — HTML/CSS: Forms and accessible labels

A label associated with an input gives it a visible and programmatic name. Match the label for attribute to the input id. The name attribute identifies a value in submitted form data. type=email and required provide browser-side validation aids; they do not replace server-side validation. Placeholders are temporary hints and should not be the only label. The example is a markup fragment; /subscribe needs a real server handler.

Example:
```html
<form action="/subscribe" method="post">
  <label for="email">Email address</label>
  <input id="email" name="email" type="email" required>
  <button type="submit">Subscribe</button>
</form>
```

How it works: The label targets the email input. The browser can check a missing or malformed address before submission. Successful storage requires a separately implemented server endpoint.

Common mistake: An input id does not replace its name attribute for ordinary form submission.

Tamil: label for மற்றும் input id ஒரே value ஆக வேண்டும். name submitted data-க்கு பயன்படும். Browser validation மட்டும் போதாது; server validation தேவை.

Thenglish: label for-um input id-um match aaganum. Submit data-ku name venum. Browser validation kooda server validation-um venum.


## note-038 — HTML/CSS: The CSS box model

An element box includes content, padding, and border; margin creates separation outside that box. With content-box, an explicit width describes content width, so padding and border add to the outer border-box width. With border-box, the specified width includes content, padding, and border. Margin remains outside in either case. The example uses border-box to make a card width easier to reason about.

Example:
```html
<style>
.card { box-sizing: border-box; width: 200px; padding: 20px; border: 2px solid #333; margin: 10px; }
</style>
<div class="card">Coding notes</div>
```

How it works: The card border-box is 200px wide. Subtract 40px horizontal padding and 4px horizontal border to get 156px content width. Horizontal margins add another 20px outside.

Common mistake: border-box includes padding and border, but it never includes margin in the specified width.

Tamil: border-box width-க்குள் content, padding, border அடங்கும்; margin வெளியே. இங்கு content width 200 - 40 - 4 = 156px.

Thenglish: border-box width-la content, padding, border include aagum; margin veliya. Inga content width 156px.


## note-039 — HTML/CSS: Flexbox axes and alignment

Flexbox arranges direct children along a main axis and a cross axis. flex-direction determines the main axis. With row in a typical horizontal writing mode, justify-content controls horizontal distribution and align-items controls vertical alignment. Changing direction changes what the axes mean. gap adds spacing between items. Wrapping is useful when a single row would overflow, though flexible sizing and content constraints must also be considered.

Example:
```html
<style>
.toolbar { display: flex; flex-direction: row; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; }
</style>
<div class="toolbar"><span>Notes</span><button type="button">Save</button></div>
```

How it works: The two direct children become flex items. In this row layout, space-between distributes extra horizontal space. align-items centers them along the cross axis.

Common mistake: justify-content is not always horizontal; its direction follows the main axis.

Tamil: Flexbox-இல் main axis-ஐ flex-direction தீர்மானிக்கும். justify-content main axis-ல்; align-items cross axis-ல் alignment செய்யும்.

Thenglish: flex-direction main axis decide pannum. justify-content main axis; align-items cross axis alignment pannum.


## note-040 — HTML/CSS: Responsive layout with media queries

A media query applies styles when its condition matches the environment, such as viewport width. Start with a usable narrow layout and add columns when enough space is available. A viewport meta tag makes mobile layout sizing behave as intended. Grid minmax(0, 1fr) permits equal tracks to shrink below intrinsic minimum content sizes, while overflow-wrap helps long text. Verify actual layouts in a browser before claiming visual correctness.

Example:
```html
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Notes Grid</title>
<style>
.notes { display: grid; grid-template-columns: 1fr; gap: 16px; overflow-wrap: anywhere; }
@media (min-width: 700px) { .notes { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
</style></head><body><main class="notes"><article><h1>Python</h1><p>Practice loops.</p></article><article><h2>SQL</h2><p>Practice queries.</p></article></main></body></html>
```

How it works: Below 700px the grid has one column. At 700px and above it uses two equal columns. This expected layout requires browser verification, which is not a console-output test.

Common mistake: A media query alone does not ensure responsiveness if fixed-width children still overflow the viewport.

Tamil: 700px-க்கு கீழே ஒரு column; 700px முதல் இரண்டு columns. Mobile viewport meta tag தேவை. உண்மையான layout-ஐ browser-ல் சோதிக்க வேண்டும்.

Thenglish: 700px keezha one column; 700px-lendhu two columns. Viewport meta tag venum. Actual layout browser-la test pannanum.


## note-041 — Python: Dictionary frequency counting

A dictionary associates keys with values. Frequency counting updates a counter for every observed key. dict.get(key, default) returns the existing value or a fallback without raising KeyError for an absent key. For hashable items, counting n inputs takes expected O(n) time under ordinary hash-table assumptions and O(k) additional storage for k distinct keys. Sort keys separately if a particular output ordering is required.

Example:
```python
words = ["code", "learn", "code"]
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
for word in sorted(counts):
    print(word, counts[word])
```

Expected output:
```text
code 2
learn 1
```

How it works: The first code creates count 1. learn creates another key. The second code increments its existing value to 2. Sorting makes display order explicit.

Common mistake: counts[word] += 1 raises KeyError for a word that has no initial value.

Tamil: Dictionary key-க்கு count வைத்துக்கொள்ளலாம். get(word, 0) புதிய key-க்கு 0 தரும்; அதனுடன் 1 சேர்க்கலாம்.

Thenglish: Dictionary-la word count store pannalaam. get(word, 0) new key-ku 0 tharum; plus 1 panni update pannu.


## note-042 — Python: Linear search and missing results

Linear search examines elements one at a time until it finds a match or reaches the end. It works on unsorted input and returns the first matching position in this implementation. The worst-case time is O(n), with O(1) extra space. Returning None when absent avoids accidentally treating a negative sentinel as a valid Python index. Specify whether a search should return one match or every match.

Example:
```python
def find_index(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return None

print(find_index([8, 3, 8], 8))
print(find_index([], 8))
```

Expected output:
```text
0
None
```

How it works: The first element matches 8, so index zero is returned. An empty list has no iterations and returns None.

Common mistake: Do not use if index to test success: a valid match at index 0 is falsey. Use index is not None.

Tamil: Linear search ஒவ்வொரு item-ஐ வரிசையாகச் சோதிக்கும். Index 0 valid result; if index மூலம் success சோதிக்கக்கூடாது. is not None வேண்டும்.

Thenglish: Linear search ovvoru item-aa check pannum. Index 0 valid; if index use panna miss aagum. is not None check pannu.


## note-043 — Python: Binary search with half-open bounds

Binary search repeatedly halves a sorted search interval. This implementation uses a half-open interval [low, high), where high is excluded. Each comparison either returns a match or removes at least one candidate, guaranteeing progress. It takes O(log n) time and O(1) extra space. Duplicate values may yield any matching index; finding the first occurrence requires a modified lower-bound search.

Example:
```python
def binary_search(items, target):
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return None

print(binary_search([1, 3, 5, 7], 5))
print(binary_search([], 5))
```

Expected output:
```text
2
None
```

How it works: The first midpoint is index 2 and matches 5. For an empty list low equals high, so the loop does not run and None is returned.

Common mistake: Do not mix inclusive high-bound updates with a half-open implementation or apply it to unsorted data.

Tamil: Sorted list-இல் search range ஒவ்வொரு முறையும் பாதியாகும். இங்கு high index சேராது. Empty list-க்கும் None பாதுகாப்பாக வரும்.

Thenglish: Sorted list-la range half-aa reduce aagum. Inga high exclude pannirukkom. Empty list-ku None varum.


## note-044 — Python: Stacks and balanced parentheses

A stack follows last-in, first-out order. Python list append and pop at the end implement common stack operations. To check round parentheses, push each opening symbol and pop for each closing symbol. A closing symbol with an empty stack is invalid; leftover opening symbols at the end are also invalid. The algorithm takes O(n) time and O(n) worst-case additional space. Other bracket types need matching-type checks.

Example:
```python
def balanced(text):
    stack = []
    for char in text:
        if char == "(":
            stack.append(char)
        elif char == ")":
            if not stack:
                return False
            stack.pop()
    return not stack

print(balanced("(a+(b))"))
print(balanced(")("))
```

Expected output:
```text
True
False
```

How it works: Every closing parenthesis in the first input removes one opening parenthesis. The second input starts with a closing symbol and is rejected immediately.

Common mistake: Counting total opening and closing symbols alone misses incorrect order such as )(.

Tamil: Stack கடைசியாக சேர்த்த item-ஐ முதலில் எடுக்கும். Bracket எண்ணிக்கை மட்டும் போதாது; வரிசையும் சரியாக இருக்க வேண்டும்.

Thenglish: Stack last-in first-out. Bracket count same irundha mattum podhaadhu; order correct-aa irukkanum.


## note-045 — Python: Queues and breadth-first traversal

A queue processes items in first-in, first-out order. collections.deque provides efficient appends and removals at opposite ends. Breadth-first search uses a queue to explore an unweighted graph by increasing edge distance from a start vertex. Mark vertices when enqueuing to avoid duplicate work. With adjacency lists, the traversal takes O(V + E) time over the reachable portion and O(V) auxiliary space.

Example:
```python
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    seen = {start}
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order

graph = {"A": ["B", "C"], "B": ["A", "D"], "C": [], "D": []}
print(" ".join(bfs(graph, "A")))
```

Expected output:
```text
A B C D
```

How it works: A enqueues B then C. B enqueues D while A is already seen. C is processed before D because it entered the queue earlier.

Common mistake: Without a visited set, cyclic graphs can cause repeated visits indefinitely.

Tamil: BFS queue பயன்படுத்தி level வாரியாக செல்கிறது. Enqueue செய்யும்போதே seen-ல் சேர்த்தால் repeated visits தவிர்க்கலாம்.

Thenglish: BFS queue use panni level-wise visit pannum. Enqueue pannumbodhe seen add pannu; duplicate visits avoid aagum.


## note-046 — Python: Recursion and factorial

Recursion occurs when a function calls itself on a smaller subproblem. A base case ends the chain and a progress step moves toward that case. Factorial of a nonnegative integer satisfies 0! = 1 and n! = n times (n-1)!. This recursive implementation uses O(n) calls and O(n) stack space. For large inputs, prefer an iterative or library solution because Python limits recursion depth; arbitrary-precision multiplication also has size-dependent cost.

Example:
```python
def factorial(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
print(factorial(0))
```

Expected output:
```text
120
1
```

How it works: factorial(5) multiplies 5, 4, 3, 2, and 1. The call at zero returns 1 and ends recursion. Invalid inputs are explicitly rejected.

Common mistake: A missing base case or a recursive argument that never approaches it leads to runaway recursion.

Tamil: Recursion function தன்னையே அழைக்கும். Base case கட்டாயம்; ஒவ்வொரு call-உம் அதை நோக்கி நகர வேண்டும். 0! = 1.

Thenglish: Recursion-na function thannaiye call pannum. Base case venum; next call adhai nokki move aaganum. 0! = 1.


## note-047 — Python: Insertion sort and loop invariants

Insertion sort grows a sorted prefix by inserting each new value into its correct position. Shift larger prefix values right, then place the saved key. The invariant is that the prefix before the current index is sorted. This in-place algorithm takes O(n squared) time in the worst case, O(n) time on already sorted data, and O(1) extra space. Using a strict greater-than comparison preserves the relative order of equal keys.

Example:
```python
def insertion_sort(items):
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key
    return items

print(insertion_sort([3, 1, 2]))
print(insertion_sort([]))
```

Expected output:
```text
[1, 2, 3]
[]
```

How it works: First 1 is inserted before 3, giving 1, 3, 2. Then 2 shifts 3 right and is inserted between 1 and 3. Empty input remains empty.

Common mistake: Save key before shifting; otherwise overwriting its position can lose the value being inserted.

Tamil: Insertion sort sorted prefix-இல் அடுத்த value-ஐ சரியான இடத்தில் வைக்கும். Shift செய்யும் முன் key-ஐ save செய்ய வேண்டும்.

Thenglish: Insertion sort sorted prefix-la next value-ai correct place-la insert pannum. Shift-ku munnaadi key save pannu.


## note-048 — Python: Memoization and repeated subproblems

Memoization stores previously computed results and reuses them for identical inputs. It is useful when recursive branches overlap. Fibonacci uses F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2). Caching reduces the number of distinct nonnegative-integer subproblems to O(n), with O(n) stored results and recursion depth. That operation count treats arithmetic as constant cost; large integers grow in size. Memoization does not remove recursion-depth limits.

Example:
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(10))
print(fib(0))
```

Expected output:
```text
55
0
```

How it works: Repeated calls such as fib(8) reuse a cached value instead of expanding another entire recursion tree. The stated input contract is a nonnegative integer.

Common mistake: An unbounded cache keeps stored entries; consider memory use and input validation in a long-running application.

Tamil: Memoization முன்பு கணக்கிட்ட result-ஐ சேமித்து மீண்டும் பயன்படுத்தும். Repeated work குறையும்; ஆனால் recursion limit மற்றும் memory கவனிக்க வேண்டும்.

Thenglish: Memoization already calculate panna result-ai cache pannum. Repeated work kuraiyum; recursion limit-um memory-um innum consider pannanum.


## note-049 — Python: Exception handling for numeric input

External input is often text and can fail conversion. Wrap a narrow conversion operation in a handler for its expected exception. Report invalid data explicitly instead of pretending conversion succeeded. Here the function returns either an integer or None for invalid integer text. Callers must distinguish None from a legitimate zero. Handle unexpected errors separately instead of catching every exception indiscriminately.

Example:
```python
def parse_integer(text):
    try:
        return int(text)
    except ValueError:
        return None

print(parse_integer("42"))
print(parse_integer("4x"))
print(parse_integer("0"))
```

Expected output:
```text
42
None
0
```

How it works: 42 converts successfully. 4x raises ValueError and becomes None. Zero is a successful conversion and must not be confused with failure.

Common mistake: if not result treats both None and 0 as falsey; use result is None to detect this function's failure signal.

Tamil: Conversion failure-க்கு None return செய்கிறோம். 0 ஒரு valid integer; failure கண்டறிய result is None சோதிக்க வேண்டும்.

Thenglish: Conversion fail aana None. 0 valid integer dhaan; failure check-ku result is None use pannu.


## note-050 — Python: Testing boundaries with assertions

A useful test checks an observable requirement, including important boundary cases. For a minimum-age rule, test below, exactly at, and above the threshold. assert raises AssertionError if its condition is false, which is convenient for this small executable example. Python optimization can disable assertions, so do not use them for essential runtime validation or access control. Passing these tests proves only the tested behavior, not every possible property.

Example:
```python
def eligible(age):
    return age >= 18

assert eligible(17) is False
assert eligible(18) is True
assert eligible(19) is True
print("3 boundary checks passed")
```

Expected output:
```text
3 boundary checks passed
```

How it works: 17 tests the lower side, 18 checks inclusivity at the boundary, and 19 checks the upper side. Using > instead of >= would fail the middle test.

Common mistake: A test suite with only a typical value may miss an off-by-one boundary defect.

Tamil: Boundary test-இல் எல்லைக்கு கீழே, சரியாக எல்லையில், மேலே values சோதிக்க வேண்டும். இங்கு 18-ஐ சேர்க்க >= தேவை.

Thenglish: Boundary-ku below, exact, above values test pannu. Inga 18 include aaganumna >= venum.
