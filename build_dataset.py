"""Rebuild the original, AI-authored educational seed dataset. Python standard library only."""
import csv, hashlib, json, pathlib, random, shutil, sqlite3, subprocess, sys, tempfile, zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent
SEEDS = []

def add(lang, topic, concepts, note, code, output, walkthrough, mistake, tamil, thenglish, difficulty='beginner'):
    SEEDS.append(dict(language=lang, topic=topic, prerequisites=concepts.split('|'), notes=note,
                      code=code, expected_output=output, walkthrough=walkthrough,
                      common_mistake=mistake, tamil_summary=tamil, thenglish_summary=thenglish,
                      difficulty=difficulty))

add('Python','Variables and numeric types','none',
    'A variable name refers to an object. Integers represent whole numbers; floats approximate real numbers. Assignment binds a name and does not declare a permanently fixed type. For numeric calculations, distinguish true division from floor division. The / operator returns a floating-point result for integer operands; // rounds the quotient down toward negative infinity. Convert input strings explicitly before arithmetic.',
    'a = 7\nb = 2\nprint(a / b)\nprint(a // b)\nprint(-7 // 2)', '3.5\n3\n-4',
    '7 / 2 gives 3.5. 7 // 2 floors 3.5 to 3. For -7 // 2, flooring -3.5 gives -4, not -3.',
    'Do not describe floor division as always removing decimal digits; negative operands reveal the difference.',
    'Variable என்பது ஒரு object-ஐக் குறிக்கும் பெயர். / வகுத்தல் முடிவைத் தரும்; // முடிவை கீழ்நோக்கி round செய்யும். அதனால் -7 // 2 என்பது -4.',
    'Variable-na object-ai refer panra name. / normal division; // quotient-ai keezha round pannum. Adhanala -7 // 2 result -4.')

add('Python','Conditions and boundaries','variables|comparison operators',
    'An if/elif/else chain selects the first branch whose condition is true. Branch order matters when ranges overlap. Write boundaries explicitly and test values immediately below, at, and above each boundary. Equality uses ==; assignment uses =. Indentation defines the blocks. A final else handles values that did not match earlier conditions.',
    'mark = 75\nif mark >= 90:\n    grade = "A"\nelif mark >= 75:\n    grade = "B"\nelse:\n    grade = "C"\nprint(grade)', 'B',
    '75 does not satisfy mark >= 90. It satisfies mark >= 75, so grade becomes B; the remaining else is skipped.',
    'Checking mark >= 75 before mark >= 90 would also capture marks above 90 and assign the wrong grade.',
    'if/elif வரிசையில் முதலில் உண்மையாகும் condition மட்டும் செயல்படும். 75 என்பது >= 75-க்குள் வரும்; எனவே B கிடைக்கும். எல்லை மதிப்புகளையும் சோதிக்க வேண்டும்.',
    'if/elif-la first true condition mattum execute aagum. 75-ku >= 75 true; B varum. Boundary values-ai test pannu.')

add('Python','Loops and inclusive sums','variables|arithmetic',
    'A for loop visits each item of an iterable. range(start, stop) includes start but excludes stop. To sum integers from 1 through n, use range(1, n + 1). Initialize an accumulator before entering the loop and update it once per item. This loop takes O(n) time and O(1) extra space for nonnegative n; an arithmetic formula is another option when only this sum is needed.',
    'n = 5\ntotal = 0\nfor number in range(1, n + 1):\n    total += number\nprint(total)', '15',
    'The loop adds 1, 2, 3, 4, and 5. The accumulator changes to 1, 3, 6, 10, then 15. For n = 0 it remains 0.',
    'range(1, n) omits n. Resetting total inside the loop loses the accumulated sum.',
    'range-இல் stop சேராது. 1 முதல் n வரை சேர்க்க range(1, n + 1) வேண்டும். total-ஐ loop-க்கு வெளியே தொடங்க வேண்டும்.',
    'range-la stop include aagaadhu. 1-lendhu n varaikkum add panna range(1, n + 1) use pannu. total-ai loop veliya initialize pannu.')

add('Python','Functions and return values','variables|arithmetic',
    'A function packages reusable behavior. Parameters receive values supplied by a caller. return sends a result back and ends the current function call; print only writes output. A function without an executed return value returns None. Returning data makes a calculation easier to reuse and test. Keep printing outside a calculation function unless displaying information is its explicit responsibility.',
    'def rectangle_area(width, height):\n    return width * height\n\narea = rectangle_area(4, 3)\nprint(area + 2)', '14',
    'The arguments 4 and 3 bind to width and height. The function returns 12. The caller stores 12, adds 2, and prints 14.',
    'Replacing return with print would leave area as None, so area + 2 would fail.',
    'return முடிவை caller-க்கு அனுப்பும்; print திரையில் மட்டும் காட்டும். இந்த function 12-ஐத் தருகிறது; அதனுடன் 2 சேர்த்தால் 14.',
    'return result-ai caller-kku anuppum; print screen-la mattum kaattum. Function 12 return pannum; adhodu 2 add panna 14.')

add('Python','Lists, aliasing and shallow copies','variables|lists',
    'A list is an ordered mutable sequence. Assigning one list variable to another does not copy the list; both names refer to the same object. list.copy() creates a new outer list. It is a shallow copy, so nested mutable objects are still shared. Use indexing only within valid bounds. Decide deliberately whether a function should mutate an input list or return a separate result.',
    'original = [1, 2]\nalias = original\ncopy = original.copy()\nalias.append(3)\nprint(original)\nprint(copy)', '[1, 2, 3]\n[1, 2]',
    'alias and original refer to one list, so appending through alias changes original. copy is a separate outer list and keeps its two items.',
    'A shallow copy does not recursively copy nested lists. Do not promise full independence for nested objects.',
    'alias மற்றும் original ஒரே list-ஐக் குறிக்கும். copy() புதிய வெளிப்புற list உருவாக்கும்; உள்ளே nested list இருந்தால் அது இன்னும் பகிரப்படும்.',
    'alias-um original-um same list. copy() pudhu outer list create pannum; nested lists irundha avai innum share aagum.')

add('JavaScript','Declarations and block scope','variables',
    'let and const are block-scoped declarations. Use const when the binding should not be reassigned and let when reassignment is needed. const does not freeze an object or array: its contents can still change. A variable declared in a nested block can have the same name as an outer variable, but this shadowing creates a separate binding and should be used carefully.',
    'const values = [1];\nvalues.push(2);\nlet count = 3;\n{\n  let count = 9;\n  console.log(count);\n}\nconsole.log(count);\nconsole.log(values.join(","));', '9\n3\n1,2',
    'The inner count is 9 only inside the block. The outer count stays 3. The const array binding remains unchanged while push modifies the array contents.',
    'const prevents rebinding, not mutation of the referenced object.',
    'const என்பது பெயருக்கு வேறு value assign செய்வதைத் தடுக்கும்; array உள்ளடக்கத்தை மாற்றலாம். Block-க்குள் உள்ள count தனியான variable.',
    'const binding-ai reassign panna mudiyaadhu; array contents-ai change pannalaam. Inner block count separate variable.')

add('JavaScript','Strict equality and conversion','primitive values',
    'Strict equality, ===, compares without converting a string into a number. Loose equality, ==, can convert types before comparison and is harder for beginners to predict. Convert user input deliberately, validate it, and then compare values of the intended type. Number() can produce NaN for invalid numeric input; Number.isNaN checks that condition. Empty strings need separate validation when they should not count as zero.',
    'const text = "5";\nconsole.log(text === 5);\nconst value = Number(text);\nconsole.log(value === 5);\nconsole.log(Number.isNaN(Number("hello")));', 'false\ntrue\ntrue',
    'The string and number differ under ===. Number converts the valid string to 5. Converting hello produces NaN, detected by Number.isNaN.',
    'NaN === NaN is false. Use Number.isNaN for a value that may be NaN.',
    '=== தானாக type conversion செய்யாது. "5" மற்றும் 5 வேறு. Number("5") செய்தபின் numeric comparison செய்யலாம்; தவறான conversion-ஐ Number.isNaN மூலம் சோதிக்கலாம்.',
    '=== automatic type conversion pannaadhu. "5"-um 5-um different. Number() convert pannitu compare pannu; invalid result-ku Number.isNaN use pannu.')

add('JavaScript','Array map and filter','arrays|arrow functions',
    'filter creates an array containing values whose predicate is truthy. map creates an array of transformed results. Neither method directly changes the original array structure, though a callback can still mutate referenced objects. For a simple numeric transformation, keep callbacks pure. A filter followed by map makes the selection and transformation steps clear and takes linear time in the input length.',
    'const numbers = [1, 2, 3, 4];\nconst result = numbers.filter(n => n % 2 === 0).map(n => n * n);\nconsole.log(result.join(","));\nconsole.log(numbers.join(","));', '4,16\n1,2,3,4',
    'filter retains 2 and 4. map squares them to 4 and 16. The original numeric array remains unchanged.',
    'With an arrow-function block body, use return explicitly; n => { n * n; } returns undefined.',
    'filter condition-க்கு பொருந்தும் items-ஐத் தேர்வு செய்கிறது. map ஒவ்வொரு item-ஐ மாற்றுகிறது. இங்கு 2, 4 தேர்வாகி 4, 16 ஆகின்றன.',
    'filter matching items-ai select pannum; map transform pannum. Inga 2, 4 select aagi square pannumbodhu 4, 16 varum.')

add('JavaScript','Promises and async await','functions|exceptions',
    'An async function always returns a Promise. await pauses that async function until the awaited value settles; it does not block the whole JavaScript runtime. A rejected awaited Promise throws inside the async function, so use try/catch when recovery is needed. Starting independent operations before awaiting them can allow concurrency; awaiting each operation immediately can serialize the work.',
    'async function double(value) {\n  return value * 2;\n}\nasync function main() {\n  const result = await double(4);\n  console.log(result);\n}\nmain().catch(error => { console.error(error); process.exitCode = 1; });', '8',
    'double returns a Promise fulfilled with 8. await obtains that value before console.log runs. The final catch handles a rejected main Promise in this Node.js example.',
    'Calling an async function without await gives a Promise, not its fulfilled value.',
    'async function Promise-ஐத் தரும். await அதன் முடிவுக்காக அந்த function-ஐ மட்டும் காத்திருக்கச் செய்கிறது; முழு runtime-ஐ block செய்யாது.',
    'async function Promise return pannum. await andha function-ai result varum varaikkum pause pannum; whole runtime block aagaadhu.', 'intermediate')

add('JavaScript','Closures and private state','functions|scope',
    'A closure is a function together with access to its lexical environment. An inner function can continue to use an outer function variable after the outer call has returned. Each factory call can create a separate environment. Closures are useful for callbacks and encapsulated state. The variable is retained, not merely a frozen snapshot of its initial value.',
    'function makeCounter() {\n  let count = 0;\n  return () => ++count;\n}\nconst first = makeCounter();\nconst second = makeCounter();\nconsole.log(first());\nconsole.log(first());\nconsole.log(second());', '1\n2\n1',
    'first retains one count and increments it twice. second was created by another call and retains a different count starting at zero.',
    'Two closures from different factory calls do not automatically share the same local state.',
    'Closure வெளிப்புற function-இன் variable-ஐ தொடர்ந்து அணுக உதவும். ஒவ்வொரு makeCounter() call-க்கும் தனி count இருப்பதால் முடிவு 1, 2, 1.',
    'Closure outer variable-ai later-um access panna help pannum. Ovvoru makeCounter() call-kum separate count; output 1, 2, 1.', 'intermediate')

add('C','Integer and floating division','variables|printf',
    'In C, dividing two integers performs integer division, discarding the fractional part toward zero. Converting an operand to double before division produces floating-point division. The type of the receiving variable alone does not change how the right-hand expression is evaluated. printf format specifiers must match the supplied argument types. Check a divisor before division because zero is not a valid integer divisor.',
    '#include <stdio.h>\nint main(void) {\n    int a = 7, b = 2;\n    printf("%d\\n", a / b);\n    printf("%.1f\\n", (double)a / b);\n    printf("%d\\n", -7 / 2);\n    return 0;\n}', '3\n3.5\n-3',
    'a / b uses integer operands and gives 3. The cast makes the next division floating point and gives 3.5. Negative integer division truncates toward zero, giving -3.',
    'double result = a / b still performs integer division first when a and b are integers.',
    'C-இல் integer division பூஜ்ஜியத்தை நோக்கி truncate செய்யும். Floating result வேண்டுமெனில் வகுக்கும் முன் operand-ஐ double ஆக மாற்ற வேண்டும்.',
    'C integer division zero direction-la truncate pannum. Decimal answer venumna divide panradhukku munnaadi operand-ai double-aa cast pannu.')

add('C','Array bounds and traversal','loops|arrays',
    'An array stores a fixed number of elements of one type. For an array of length n, valid indices run from zero through n - 1. Access outside that range is undefined behavior. When the array object is directly in scope, sizeof array / sizeof array[0] computes its element count. This expression does not determine an array length from a function parameter, where the parameter is adjusted to a pointer.',
    '#include <stdio.h>\nint main(void) {\n    int values[] = {2, 4, 6};\n    size_t n = sizeof values / sizeof values[0];\n    int sum = 0;\n    for (size_t i = 0; i < n; ++i) { sum += values[i]; }\n    printf("%d\\n", sum);\n    return 0;\n}', '12',
    'The element count is 3. Indices 0, 1, and 2 contribute 2, 4, and 6. The i < n condition prevents an access at index 3.',
    'i <= n accesses one element beyond the array. Pass a separate length to functions that receive array data.',
    'n items உள்ள array-இன் valid index 0 முதல் n-1 வரை. i < n வேண்டும்; i <= n பயன்படுத்தினால் எல்லைக்கு வெளியே access ஆகும்.',
    'n items array-ku index 0-lendhu n-1. i < n use pannu; i <= n potta out-of-bounds access aagum.')

add('C','Pointers and modifying caller data','variables|functions',
    'A pointer stores an address. The & operator obtains an object address and unary * accesses the pointed-to object. C passes arguments by value, including pointer arguments. Passing a pointer value allows a function to change the pointed-to caller object. Dereference only valid pointers whose objects are still alive. A null check prevents one error category but does not prove that every non-null pointer is valid.',
    '#include <stdio.h>\nvoid increment(int *value) {\n    if (value != NULL) { ++*value; }\n}\nint main(void) {\n    int count = 4;\n    increment(&count);\n    printf("%d\\n", count);\n    return 0;\n}', '5',
    'The caller passes the address of count. The function receives a copy of that address and increments the original integer through it.',
    'C does not become pass-by-reference just because a pointer is passed; the pointer itself is passed by value.',
    'Pointer முகவரியை வைத்திருக்கும். &count அதன் முகவரியைத் தரும்; *value மூலம் அசல் count மாறும். Pointer argument-உம் value ஆகவே pass ஆகிறது.',
    'Pointer address store pannum. &count address tharum; *value use panni original count-ai change pannalaam. Pointer-um pass-by-value dhaan.')

add('C','Strings and null termination','arrays|characters',
    'A C string is a sequence of characters terminated by a null character, written \\0. Storage must include room for this terminator. strlen counts characters before the terminator, while sizeof a directly visible array counts its entire storage in bytes. strlen requires a valid terminated string. Do not use it on arbitrary uninitialized buffers. Avoid writing through a pointer to a string literal.',
    '#include <stdio.h>\n#include <string.h>\nint main(void) {\n    char name[] = "Ada";\n    printf("%zu\\n", strlen(name));\n    printf("%zu\\n", sizeof name);\n    return 0;\n}', '3\n4',
    'The array holds A, d, a, and the null terminator. strlen reports three characters; sizeof reports four bytes of array storage.',
    'A three-byte array cannot hold the complete terminated string Ada. Reserve an additional byte.',
    'C string முடிவில் \\0 இருக்கும். "Ada"-க்கு 3 எழுத்துகள் இருந்தாலும் terminator உட்பட 4 bytes தேவை. strlen 3; sizeof name 4.',
    'C string end-la \\0 irukkum. Ada-ku 3 characters plus terminator serthu 4 bytes venum. strlen 3; sizeof name 4.')

add('C','Dynamic allocation and cleanup','pointers|arrays',
    'malloc requests dynamically allocated storage and returns a pointer or NULL on failure. Check the result before use. The contents are initially uninitialized. Initialize elements before reading them, and call free exactly once when the allocation is no longer needed. After free, the former pointer must not be dereferenced. For externally supplied sizes, check that the requested byte count does not overflow.',
    '#include <stdio.h>\n#include <stdlib.h>\nint main(void) {\n    size_t n = 3;\n    int *items = malloc(n * sizeof *items);\n    if (items == NULL) { return 1; }\n    for (size_t i = 0; i < n; ++i) { items[i] = (int)i + 1; }\n    printf("%d\\n", items[0] + items[1] + items[2]);\n    free(items);\n    return 0;\n}', '6',
    'The program allocates space for three integers, checks success, writes 1, 2, and 3, prints their sum, and releases the allocation.',
    'Do not read malloc storage before initialization, free it twice, or access it after free.',
    'malloc storage ஒதுக்கும்; failure வந்தால் NULL கிடைக்கும். முதலில் சோதித்து values எழுத வேண்டும். வேலை முடிந்ததும் free செய்ய வேண்டும்; பிறகு access கூடாது.',
    'malloc memory allocate pannum; NULL check pannu. Values initialize pannitu use pannu. Mudinja free pannu; adhukku approm access panna koodaadhu.', 'intermediate')

add('C++','Vectors and safe iteration','variables|loops',
    'std::vector is a dynamic sequence that owns its elements and manages storage automatically. push_back appends an element. A range-based for loop is convenient when an index is unnecessary. vector::at performs bounds checking and throws on an invalid index; operator[] does not perform that check. Operations that reallocate vector storage can invalidate existing pointers, references, and iterators to elements.',
    '#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> values{2, 4};\n    values.push_back(6);\n    int sum = 0;\n    for (int value : values) { sum += value; }\n    std::cout << sum << "\\n";\n}', '12',
    'push_back extends the vector to 2, 4, 6. The range loop reads each integer by value and accumulates a sum of 12.',
    'Do not keep using an old element reference after a vector operation that reallocated storage.',
    'vector அளவை மாற்றிக்கொள்ளும் sequence. push_back item சேர்க்கும். Storage reallocate ஆனால் பழைய element reference செல்லாததாகலாம்.',
    'vector size grow aagum; push_back item add pannum. Reallocation nadandha old references invalid aagalaam.')

add('C++','Value and reference parameters','functions|variables',
    'A value parameter is a separate object initialized from the argument. A reference parameter aliases the caller object, allowing changes to reach the caller. A const reference can provide read-only access without copying a large object. Choose the parameter form based on whether mutation is intended and whether copying is inexpensive. A reference must not outlive the object it refers to.',
    '#include <iostream>\nvoid by_value(int x) { ++x; }\nvoid by_reference(int& x) { ++x; }\nint main() {\n    int value = 3;\n    by_value(value);\n    std::cout << value << "\\n";\n    by_reference(value);\n    std::cout << value << "\\n";\n}', '3\n4',
    'by_value increments only its own copy, leaving value at 3. by_reference aliases value and increments the caller object to 4.',
    'Do not return a reference to a local variable that is destroyed when the function ends.',
    'Value parameter copy-ஐ மாற்றும். Reference parameter caller variable-ஐ மாற்றும். Function local variable-க்கு reference return செய்யக்கூடாது.',
    'Value parameter copy-ai mattum change pannum. Reference parameter caller variable-ai change pannum. Local variable reference-ai return pannaadhe.')

add('C++','Sorting and binary search','vectors|algorithms',
    'std::sort rearranges a random-access range into order. std::binary_search checks whether a value occurs in an appropriately ordered range using the same ordering relation. Sorting a vector first enables repeated logarithmic-comparison searches. Sorting costs O(n log n) comparisons; a single linear scan can be more appropriate if only one membership query is needed. The algorithm does not automatically sort its input.',
    '#include <algorithm>\n#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> values{7, 1, 4};\n    std::sort(values.begin(), values.end());\n    std::cout << std::boolalpha << std::binary_search(values.begin(), values.end(), 4) << "\\n";\n    std::cout << std::binary_search(values.begin(), values.end(), 2) << "\\n";\n}', 'true\nfalse',
    'Sorting produces 1, 4, 7. Searching this ordered vector finds 4 and does not find 2.',
    'Using binary_search on arbitrary unsorted input violates its ordering requirements.',
    'Binary search-க்கு சரியான வரிசையில் உள்ள data தேவை. sort செய்தபின் 1, 4, 7 கிடைக்கும்; 4 உள்ளது, 2 இல்லை.',
    'Binary search-ku ordered data venum. sort pannina 1, 4, 7; 4 irukku, 2 illa.', 'intermediate')

add('C++','Classes and encapsulation','functions|objects',
    'A class combines data and operations. Private members cannot be accessed directly by ordinary outside code, allowing public methods to control updates. A constructor initializes each new object. const on a member function means that it does not modify ordinary data members through that object. Encapsulation supports invariants, but declaring data private does not itself guarantee that every method preserves them.',
    '#include <iostream>\nclass Counter {\n    int value_;\npublic:\n    explicit Counter(int start) : value_(start) {}\n    void increment() { ++value_; }\n    int value() const { return value_; }\n};\nint main() {\n    Counter count(2);\n    count.increment();\n    std::cout << count.value() << "\\n";\n}', '3',
    'The constructor initializes value_ to 2. increment changes it to 3. The public read-only accessor returns the stored value.',
    'Class members are private by default in C++; a public section is needed for operations intended for callers.',
    'Class data மற்றும் functions-ஐ சேர்க்கிறது. Private data-ஐ public methods வழியாக மாற்றலாம். Constructor தொடக்க value-ஐ அமைக்கிறது.',
    'Class data-um functions-um group pannum. Private data-ai public methods moolama change pannalaam. Constructor starting value set pannum.')

add('C++','RAII and unique ownership','pointers|objects',
    'RAII connects a resource lifetime to an object lifetime: the destructor releases the resource. std::unique_ptr represents exclusive ownership of a dynamically allocated object. It cannot be copied but can be moved, transferring ownership. std::make_unique constructs the managed object. Automatic cleanup reduces leaks, while borrowed raw pointers and references still require lifetime care.',
    '#include <iostream>\n#include <memory>\n#include <utility>\nint main() {\n    auto first = std::make_unique<int>(8);\n    auto second = std::move(first);\n    std::cout << std::boolalpha << (first == nullptr) << "\\n";\n    std::cout << *second << "\\n";\n}', 'true\n8',
    'Moving transfers ownership to second and leaves first empty. second still owns the integer 8 and automatically deletes it when its scope ends.',
    'Do not dereference first after the move; it no longer owns an object.',
    'unique_ptr ஒரு object-க்கு தனி ownership தரும். move செய்தால் ownership second-க்கு போகும்; first காலியாகும். Scope முடிவில் cleanup தானாக நடக்கும்.',
    'unique_ptr exclusive owner. move pannina ownership second-kku pogum; first empty. Scope end-la cleanup automatic.', 'intermediate')

add('Java','Primitives and integer division','variables|arithmetic',
    'Java primitive numeric types include int and double. Division of two int values performs integer division, truncating toward zero. Casting an operand to double before division produces a floating-point calculation. Casting the already computed integer quotient cannot restore the lost fractional part. Integer arithmetic can overflow; choosing a wider type or explicit checked operations depends on the required range.',
    'public class Main {\n    public static void main(String[] args) {\n        int a = 7, b = 2;\n        System.out.println(a / b);\n        System.out.println((double) a / b);\n    }\n}', '3\n3.5',
    'The first expression uses two integers and yields 3. The second casts a before division, so the quotient is 3.5.',
    '(double) (a / b) converts 3 to 3.0 after integer division; it does not produce 3.5.',
    'Java-வில் இரண்டு int values-ஐ வகுத்தால் integer result வரும். வகுக்கும் முன் ஒரு operand-ஐ double ஆக்கினால் 3.5 கிடைக்கும்.',
    'Rendu int values divide pannina integer result. Division-ku munnaadi oru operand-ai double cast pannina 3.5 varum.')

add('Java','String equality and immutability','objects|variables',
    'String objects are immutable: operations such as toUpperCase return a string rather than changing the existing object. Use equals to compare string content. The == operator compares reference identity for objects. String interning can make == appear to work for some literals, which is not a reliable content comparison strategy. For a possibly null variable, a known non-null literal can be the equals receiver.',
    'public class Main {\n    public static void main(String[] args) {\n        String a = new String("code");\n        String b = new String("code");\n        System.out.println(a == b);\n        System.out.println(a.equals(b));\n        System.out.println(a.toUpperCase());\n        System.out.println(a);\n    }\n}', 'false\ntrue\nCODE\ncode',
    'The two new objects have different identities but equal content. toUpperCase returns CODE; a still refers to the original lowercase content.',
    'Do not use == as the general test for equal string content.',
    'String content ஒப்பிட equals வேண்டும்; == object reference-ஐ ஒப்பிடும். String immutable என்பதால் toUpperCase அசல் value-ஐ மாற்றாது.',
    'String content compare panna equals use pannu. == reference compare pannum. toUpperCase original string-ai maathaadhu.')

add('Java','Classes and constructors','variables|methods',
    'A class defines the structure and behavior of objects. Instance fields belong to each object. A constructor has the class name and no return type; it initializes a new instance. Private fields can be exposed through controlled methods. this refers to the current object and helps distinguish a field from a parameter with the same name. Static fields instead belong to the class.',
    'public class Main {\n    static class Student {\n        private final String name;\n        Student(String name) { this.name = name; }\n        String greeting() { return "Hello, " + name; }\n    }\n    public static void main(String[] args) {\n        Student student = new Student("Priyan");\n        System.out.println(student.greeting());\n    }\n}', 'Hello, Priyan',
    'new creates a Student and calls the constructor. this.name receives the supplied name. greeting reads that object field and returns the greeting.',
    'Writing a return type on a constructor-like declaration makes it a method instead of a constructor.',
    'Constructor புதிய object-ஐ initialize செய்கிறது; return type கிடையாது. this.name field-ஐக் குறிக்கும்; name parameter-ஐக் குறிக்கும்.',
    'Constructor new object initialize pannum; return type illa. this.name field; name parameter.')

add('Java','ArrayList and generic types','loops|objects',
    'ArrayList is a resizable list. A generic type argument such as Integer expresses which element type is accepted and supports compile-time checking. Primitive int values are boxed as Integer when added. get uses a zero-based index; size gives the current element count. An enhanced for loop is convenient for reading elements. Removing elements structurally inside that loop needs a suitable iterator or another deliberate strategy.',
    'import java.util.ArrayList;\npublic class Main {\n    public static void main(String[] args) {\n        ArrayList<Integer> values = new ArrayList<>();\n        values.add(3);\n        values.add(5);\n        int total = 0;\n        for (int value : values) { total += value; }\n        System.out.println(total);\n        System.out.println(values.size());\n    }\n}', '8\n2',
    'The list receives two boxed integers. Iteration unboxes them for addition, giving 8. size reports two elements.',
    'ArrayList<int> is invalid; Java generic type arguments must be reference types such as Integer.',
    'ArrayList அளவை வளர்த்துக்கொள்ளலாம். Generic type-க்கு int அல்ல Integer வேண்டும். size() தற்போதைய item எண்ணிக்கையைத் தரும்.',
    'ArrayList grow aagum. Generic type-la int use panna mudiyaadhu; Integer venum. size() item count tharum.')

add('Java','Exception handling','methods|control flow',
    'An exception interrupts normal execution until a matching handler is found. Use try/catch around operations where a known failure can be handled meaningfully. Catch a specific exception rather than hiding every failure. Integer.parseInt converts suitable decimal text and throws NumberFormatException for invalid input or values outside the int range. Report or recover from the problem explicitly instead of returning a fabricated successful result.',
    'public class Main {\n    public static void main(String[] args) {\n        try {\n            int value = Integer.parseInt("12x");\n            System.out.println(value);\n        } catch (NumberFormatException error) {\n            System.out.println("Invalid integer");\n        }\n    }\n}', 'Invalid integer',
    '12x is not a valid integer representation. parseInt throws, the print inside try is skipped, and the matching catch prints the message.',
    'An empty catch block can hide a real error and make later behavior confusing.',
    'parseInt-க்கு தவறான text கொடுத்தால் NumberFormatException வரும். Specific catch மூலம் அதை கையாள வேண்டும்; error-ஐ மறைக்கக்கூடாது.',
    'parseInt-ku invalid text kudutha NumberFormatException varum. Specific catch-la handle pannu; silent-aa ignore pannaadhe.')

add('TypeScript','Type annotations and inference','JavaScript variables',
    'TypeScript adds static checking to JavaScript. An annotation specifies an intended type; inference often determines it from an initializer. A type error is a development-time diagnostic, not runtime validation of external data. Type information is generally erased when compiling to JavaScript. Keep checks enabled and validate untrusted data at runtime where it enters the program.',
    'const price: number = 20;\nconst quantity = 3;\nconst total: number = price * quantity;\nconsole.log(total);', '60',
    'price is annotated as number and quantity is inferred as number. Their product has numeric type and evaluates to 60.',
    'A type annotation does not convert a string to a number or validate a network response at runtime.',
    'TypeScript type annotation compile நேரத்தில் உதவும்; runtime data-ஐ தானாக validate செய்யாது. number annotation string-ஐ number ஆக மாற்றாது.',
    'Type annotation compile-time check-ku help pannum; runtime validation illa. number annotation string-ai convert pannaadhu.')

add('TypeScript','Union types and narrowing','functions|JavaScript typeof',
    'A union allows values from more than one type. Before using an operation available on only one member, narrow the union with a runtime condition such as typeof. TypeScript uses that condition to understand which operations are safe in each branch. Avoid broad type assertions that merely silence the checker without checking the actual value.',
    'function describe(value: string | number): string {\n  if (typeof value === "string") {\n    return value.toUpperCase();\n  }\n  return value.toFixed(1);\n}\nconsole.log(describe("hello"));\nconsole.log(describe(4));', 'HELLO\n4.0',
    'The string branch can call toUpperCase. After that branch returns, the remaining value is a number and can call toFixed.',
    'Calling value.toUpperCase before narrowing fails because numbers do not provide that method.',
    'Union type-இல் பல type values வரலாம். typeof சோதனை மூலம் narrow செய்தபின் அந்த type-க்கான method பயன்படுத்தலாம்.',
    'Union-la multiple types varalaam. typeof check panni narrow pannitu matching method use pannu.')

add('TypeScript','Object types and optional fields','objects|functions',
    'An interface describes an object shape. An optional property may be absent, so code must handle the missing case. The nullish coalescing operator ?? supplies a default only for null or undefined and preserves valid false, zero, and empty-string values. Static shape checking does not by itself guarantee that external JSON follows an interface.',
    'interface Student { name: string; score?: number; }\nfunction report(student: Student): string {\n  return `${student.name}: ${student.score ?? "not graded"}`;\n}\nconsole.log(report({ name: "Asha", score: 0 }));\nconsole.log(report({ name: "Ravi" }));', 'Asha: 0\nRavi: not graded',
    'The zero score is kept because zero is not null or undefined. The missing score is undefined, so the fallback text appears.',
    'Using || for this fallback would incorrectly replace a valid score of zero.',
    'Optional field இல்லாமல் இருக்கலாம். ?? என்பது null அல்லது undefined வந்தால் மட்டும் default தரும்; 0 போன்ற valid value-ஐ வைத்திருக்கும்.',
    'Optional field missing aagalaam. ?? null/undefined-ku mattum default tharum; 0-ai replace pannaadhu.')

add('TypeScript','Generic functions','functions|arrays',
    'A generic function expresses a relationship between input and output types without replacing them with any. A type parameter is inferred from each call or supplied explicitly. Reading the first item of an array may return undefined when the array is empty, so the return type should represent that possibility. Generics improve static precision but do not manufacture missing runtime values.',
    'function first<T>(items: T[]): T | undefined {\n  return items[0];\n}\nconsole.log(first<number>([8, 9]));\nconsole.log(first<string>([]));', '8\nundefined',
    'For the numeric call, T is number and the first item is 8. For the empty string array there is no first item, so the result is undefined.',
    'Promising return type T for an unrestricted empty array hides an actual missing-value case.',
    'Generic input/output type தொடர்பை பாதுகாக்கும். Empty array-க்கு முதல் item இல்லை; எனவே T | undefined return type சரியானது.',
    'Generic input-output type relation maintain pannum. Empty array first item undefined; return type T | undefined venum.', 'intermediate')

add('TypeScript','Unknown values and runtime guards','unions|objects',
    'unknown can hold any value but requires checking before type-specific use. This makes it useful at trust boundaries. A user-defined type guard returns a type predicate and must genuinely verify the properties it promises. Check for null because typeof null is object. A guard that merely returns true misleads the checker and provides no runtime safety.',
    'function hasName(value: unknown): value is { name: string } {\n  return typeof value === "object" && value !== null\n    && "name" in value && typeof value.name === "string";\n}\nfunction greet(value: unknown): string {\n  return hasName(value) ? `Hi ${value.name}` : "Invalid user";\n}\nconsole.log(greet({ name: "Priyan" }));\nconsole.log(greet(null));', 'Hi Priyan\nInvalid user',
    'The object passes the object, null, property, and string checks. null fails before property access, so greet safely returns Invalid user.',
    'A type assertion such as value as User is not a substitute for runtime validation.',
    'unknown value-ஐ பயன்படுத்தும் முன் சோதிக்க வேண்டும். typeof null என்பது object; அதனால் null-ஐ தனியாக விலக்க வேண்டும். Type assertion validation அல்ல.',
    'unknown use panradhukku munnaadi check pannu. typeof null object dhaan; null check separate-aa venum. Type assertion validation kedaiyaadhu.', 'intermediate')

add('SQL','SELECT filtering and ordering','tables|rows',
    'SELECT retrieves columns from matching rows. WHERE filters rows before the final result is returned. ORDER BY makes the requested ordering explicit; without it, do not rely on a particular row order. Use additional ordering columns to resolve ties where determinism matters. SQL examples in this dataset use SQLite and include their own setup so they can be run independently.',
    "CREATE TABLE students (name TEXT, mark INTEGER);\nINSERT INTO students VALUES ('Asha', 80), ('Ravi', 65), ('Meena', 90);\nSELECT name, mark FROM students WHERE mark >= 80 ORDER BY mark DESC, name ASC;", 'Meena|90\nAsha|80',
    'The WHERE condition removes Ravi. ORDER BY puts 90 before 80; the name column supplies a tie-breaker if equal marks occur.',
    'A result that happens to look sorted without ORDER BY does not establish a guaranteed order.',
    'WHERE matching rows-ஐ தேர்வு செய்யும். ORDER BY வரிசையை உறுதி செய்யும். இங்கு 80 மற்றும் அதற்கு மேல் marks உள்ளவர்கள் மட்டும் வருவார்கள்.',
    'WHERE rows filter pannum; ORDER BY order set pannum. Inga mark >= 80 students mattum varuvaanga.')

add('SQL','NULL and missing values','SELECT|WHERE',
    'NULL represents missing or unknown information. Ordinary equality comparisons with NULL evaluate to unknown rather than true. Use IS NULL or IS NOT NULL to test missingness. WHERE retains rows only when its condition is true. COALESCE returns the first non-NULL argument and can provide display defaults without modifying stored data.',
    "CREATE TABLE students (name TEXT, email TEXT);\nINSERT INTO students VALUES ('Asha', NULL), ('Ravi', 'ravi@example.test');\nSELECT name, COALESCE(email, 'missing') FROM students WHERE email IS NULL ORDER BY name;", 'Asha|missing',
    'Asha has a NULL email and matches IS NULL. COALESCE displays missing. Ravi has an email and is filtered out.',
    'email = NULL does not select missing emails; use email IS NULL.',
    'NULL missing அல்லது unknown value-ஐக் குறிக்கும். அதை = NULL மூலம் சோதிக்கக்கூடாது; IS NULL வேண்டும். COALESCE display default தரலாம்.',
    'NULL-na missing/unknown. = NULL use pannaadhe; IS NULL use pannu. COALESCE default display panna help pannum.')

add('SQL','Grouping and aggregate filters','SELECT|WHERE',
    'GROUP BY collects rows into groups for aggregate calculations such as COUNT, SUM, and AVG. WHERE filters input rows before grouping; HAVING filters grouped results. COUNT(*) counts rows, while COUNT(column) excludes NULL values in that column. Select grouping columns or appropriate aggregates so that each output value is meaningful for its group.',
    "CREATE TABLE marks (department TEXT, score INTEGER);\nINSERT INTO marks VALUES ('IT', 80), ('IT', 90), ('ECE', 70);\nSELECT department, COUNT(*), AVG(score) FROM marks GROUP BY department HAVING COUNT(*) >= 2 ORDER BY department;", 'IT|2|85.0',
    'IT forms a two-row group with average 85. ECE forms a one-row group and is removed by HAVING.',
    'Use HAVING for a condition on COUNT(*); WHERE is evaluated before those grouped counts exist.',
    'GROUP BY rows-ஐ groups ஆக்கும். WHERE grouping-க்கு முன் filter செய்யும்; HAVING group result-ஐ filter செய்யும். IT average 85.',
    'GROUP BY groups create pannum. WHERE grouping-ku munnaadi; HAVING grouping-ku approm filter pannum. IT average 85.')

add('SQL','LEFT JOIN and unmatched rows','tables|keys',
    'A LEFT JOIN preserves every row from its left input and adds matching right-side data. When no right row matches, right-side columns are NULL. Join using the intended key relationship; duplicate matching keys can produce multiple result rows. A right-table condition placed in WHERE can remove NULL-extended rows, changing the result from the intended outer-join behavior.',
    "CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE submissions (student_id INTEGER, title TEXT);\nINSERT INTO students VALUES (1, 'Asha'), (2, 'Ravi');\nINSERT INTO submissions VALUES (1, 'Loops');\nSELECT s.name, COALESCE(p.title, 'none') FROM students AS s LEFT JOIN submissions AS p ON s.id = p.student_id ORDER BY s.id;", 'Asha|Loops\nRavi|none',
    'Asha matches the submission. Ravi has none, but the left join retains his row and COALESCE displays none for the missing title.',
    'Do not assume a join produces one row per student if the right table can contain several submissions per student.',
    'LEFT JOIN இடது table-இன் அனைத்து rows-ஐ வைத்திருக்கும். Match இல்லாவிட்டால் வலது columns NULL. பல matches இருந்தால் பல output rows வரும்.',
    'LEFT JOIN left table rows ellam retain pannum. Match illa-na right columns NULL. Multiple matches-na multiple rows varum.', 'intermediate')

add('SQL','Transactions and rollback','INSERT|UPDATE',
    'A transaction groups changes into a unit that can be committed or rolled back. COMMIT makes successful changes persistent; ROLLBACK cancels uncommitted changes in the transaction. Application code must still validate business conditions and handle errors. A transaction does not automatically prove that the intended update was correct. This example uses simple inventory data and intentionally rolls back a change.',
    'CREATE TABLE stock (id INTEGER PRIMARY KEY, quantity INTEGER);\nINSERT INTO stock VALUES (1, 10);\nBEGIN TRANSACTION;\nUPDATE stock SET quantity = quantity - 2 WHERE id = 1;\nROLLBACK;\nSELECT quantity FROM stock WHERE id = 1;', '10',
    'The update temporarily changes the quantity to 8. ROLLBACK cancels that transaction, restoring the previously committed quantity 10.',
    'Do not tell a user that a change was saved before the transaction has committed successfully.',
    'Transaction changes-ஐ ஒன்றாக commit அல்லது rollback செய்யலாம். இங்கு 10-இல் 2 குறைத்தாலும் rollback காரணமாக மீண்டும் 10 இருக்கும்.',
    'Transaction changes-ai commit illa rollback pannalaam. Inga 2 reduce pannitu rollback panrom; quantity 10-aa irukkum.', 'intermediate')

add('HTML/CSS','Semantic page structure','none',
    'HTML describes document structure and meaning. Use a real heading hierarchy and semantic elements such as header, nav, main, and footer where their meaning fits. A link navigates to a resource or location; a button triggers an action. Include a descriptive page title and language attribute. Semantic HTML gives browsers and assistive technology useful information, but accessibility also depends on content and interaction quality.',
    '<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8"><title>Study Notes</title></head>\n<body>\n<header><h1>Study Notes</h1></header>\n<nav aria-label="Main"><a href="#loops">Loops</a></nav>\n<main><section id="loops"><h2>Loops</h2><p>A loop repeats work.</p></section></main>\n<footer><p>Practice daily.</p></footer>\n</body></html>', None,
    'The page has one main content area and a section headed Loops. The navigation link targets that section ID. This is a browser document, not a console program.',
    'Do not replace every element with a div or choose heading levels solely for their default visual size.',
    'HTML structure மற்றும் meaning தருகிறது. Navigation-க்கு link; action-க்கு button. Heading levels content வரிசைப்படி இருக்க வேண்டும்.',
    'HTML structure-um meaning-um tharum. Navigate panna link; action panna button. Heading order content hierarchy-ku match aaganum.')

add('HTML/CSS','Forms and accessible labels','HTML elements',
    'A label associated with an input gives it a visible and programmatic name. Match the label for attribute to the input id. The name attribute identifies a value in submitted form data. type=email and required provide browser-side validation aids; they do not replace server-side validation. Placeholders are temporary hints and should not be the only label. The example is a markup fragment; /subscribe needs a real server handler.',
    '<form action="/subscribe" method="post">\n  <label for="email">Email address</label>\n  <input id="email" name="email" type="email" required>\n  <button type="submit">Subscribe</button>\n</form>', None,
    'The label targets the email input. The browser can check a missing or malformed address before submission. Successful storage requires a separately implemented server endpoint.',
    'An input id does not replace its name attribute for ordinary form submission.',
    'label for மற்றும் input id ஒரே value ஆக வேண்டும். name submitted data-க்கு பயன்படும். Browser validation மட்டும் போதாது; server validation தேவை.',
    'label for-um input id-um match aaganum. Submit data-ku name venum. Browser validation kooda server validation-um venum.')

add('HTML/CSS','The CSS box model','HTML elements|CSS selectors',
    'An element box includes content, padding, and border; margin creates separation outside that box. With content-box, an explicit width describes content width, so padding and border add to the outer border-box width. With border-box, the specified width includes content, padding, and border. Margin remains outside in either case. The example uses border-box to make a card width easier to reason about.',
    '<style>\n.card { box-sizing: border-box; width: 200px; padding: 20px; border: 2px solid #333; margin: 10px; }\n</style>\n<div class="card">Coding notes</div>', None,
    'The card border-box is 200px wide. Subtract 40px horizontal padding and 4px horizontal border to get 156px content width. Horizontal margins add another 20px outside.',
    'border-box includes padding and border, but it never includes margin in the specified width.',
    'border-box width-க்குள் content, padding, border அடங்கும்; margin வெளியே. இங்கு content width 200 - 40 - 4 = 156px.',
    'border-box width-la content, padding, border include aagum; margin veliya. Inga content width 156px.')

add('HTML/CSS','Flexbox axes and alignment','CSS box model',
    'Flexbox arranges direct children along a main axis and a cross axis. flex-direction determines the main axis. With row in a typical horizontal writing mode, justify-content controls horizontal distribution and align-items controls vertical alignment. Changing direction changes what the axes mean. gap adds spacing between items. Wrapping is useful when a single row would overflow, though flexible sizing and content constraints must also be considered.',
    '<style>\n.toolbar { display: flex; flex-direction: row; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; }\n</style>\n<div class="toolbar"><span>Notes</span><button type="button">Save</button></div>', None,
    'The two direct children become flex items. In this row layout, space-between distributes extra horizontal space. align-items centers them along the cross axis.',
    'justify-content is not always horizontal; its direction follows the main axis.',
    'Flexbox-இல் main axis-ஐ flex-direction தீர்மானிக்கும். justify-content main axis-ல்; align-items cross axis-ல் alignment செய்யும்.',
    'flex-direction main axis decide pannum. justify-content main axis; align-items cross axis alignment pannum.')

add('HTML/CSS','Responsive layout with media queries','CSS selectors|layout',
    'A media query applies styles when its condition matches the environment, such as viewport width. Start with a usable narrow layout and add columns when enough space is available. A viewport meta tag makes mobile layout sizing behave as intended. Grid minmax(0, 1fr) permits equal tracks to shrink below intrinsic minimum content sizes, while overflow-wrap helps long text. Verify actual layouts in a browser before claiming visual correctness.',
    '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Notes Grid</title>\n<style>\n.notes { display: grid; grid-template-columns: 1fr; gap: 16px; overflow-wrap: anywhere; }\n@media (min-width: 700px) { .notes { grid-template-columns: repeat(2, minmax(0, 1fr)); } }\n</style></head><body><main class="notes"><article><h1>Python</h1><p>Practice loops.</p></article><article><h2>SQL</h2><p>Practice queries.</p></article></main></body></html>', None,
    'Below 700px the grid has one column. At 700px and above it uses two equal columns. This expected layout requires browser verification, which is not a console-output test.',
    'A media query alone does not ensure responsiveness if fixed-width children still overflow the viewport.',
    '700px-க்கு கீழே ஒரு column; 700px முதல் இரண்டு columns. Mobile viewport meta tag தேவை. உண்மையான layout-ஐ browser-ல் சோதிக்க வேண்டும்.',
    '700px keezha one column; 700px-lendhu two columns. Viewport meta tag venum. Actual layout browser-la test pannanum.')

add('Python','Dictionary frequency counting','loops|dictionaries',
    'A dictionary associates keys with values. Frequency counting updates a counter for every observed key. dict.get(key, default) returns the existing value or a fallback without raising KeyError for an absent key. For hashable items, counting n inputs takes expected O(n) time under ordinary hash-table assumptions and O(k) additional storage for k distinct keys. Sort keys separately if a particular output ordering is required.',
    'words = ["code", "learn", "code"]\ncounts = {}\nfor word in words:\n    counts[word] = counts.get(word, 0) + 1\nfor word in sorted(counts):\n    print(word, counts[word])', 'code 2\nlearn 1',
    'The first code creates count 1. learn creates another key. The second code increments its existing value to 2. Sorting makes display order explicit.',
    'counts[word] += 1 raises KeyError for a word that has no initial value.',
    'Dictionary key-க்கு count வைத்துக்கொள்ளலாம். get(word, 0) புதிய key-க்கு 0 தரும்; அதனுடன் 1 சேர்க்கலாம்.',
    'Dictionary-la word count store pannalaam. get(word, 0) new key-ku 0 tharum; plus 1 panni update pannu.')

add('Python','Linear search and missing results','loops|lists',
    'Linear search examines elements one at a time until it finds a match or reaches the end. It works on unsorted input and returns the first matching position in this implementation. The worst-case time is O(n), with O(1) extra space. Returning None when absent avoids accidentally treating a negative sentinel as a valid Python index. Specify whether a search should return one match or every match.',
    'def find_index(items, target):\n    for index, value in enumerate(items):\n        if value == target:\n            return index\n    return None\n\nprint(find_index([8, 3, 8], 8))\nprint(find_index([], 8))', '0\nNone',
    'The first element matches 8, so index zero is returned. An empty list has no iterations and returns None.',
    'Do not use if index to test success: a valid match at index 0 is falsey. Use index is not None.',
    'Linear search ஒவ்வொரு item-ஐ வரிசையாகச் சோதிக்கும். Index 0 valid result; if index மூலம் success சோதிக்கக்கூடாது. is not None வேண்டும்.',
    'Linear search ovvoru item-aa check pannum. Index 0 valid; if index use panna miss aagum. is not None check pannu.')

add('Python','Binary search with half-open bounds','loops|sorted lists',
    'Binary search repeatedly halves a sorted search interval. This implementation uses a half-open interval [low, high), where high is excluded. Each comparison either returns a match or removes at least one candidate, guaranteeing progress. It takes O(log n) time and O(1) extra space. Duplicate values may yield any matching index; finding the first occurrence requires a modified lower-bound search.',
    'def binary_search(items, target):\n    low, high = 0, len(items)\n    while low < high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid\n    return None\n\nprint(binary_search([1, 3, 5, 7], 5))\nprint(binary_search([], 5))', '2\nNone',
    'The first midpoint is index 2 and matches 5. For an empty list low equals high, so the loop does not run and None is returned.',
    'Do not mix inclusive high-bound updates with a half-open implementation or apply it to unsorted data.',
    'Sorted list-இல் search range ஒவ்வொரு முறையும் பாதியாகும். இங்கு high index சேராது. Empty list-க்கும் None பாதுகாப்பாக வரும்.',
    'Sorted list-la range half-aa reduce aagum. Inga high exclude pannirukkom. Empty list-ku None varum.', 'intermediate')

add('Python','Stacks and balanced parentheses','lists|loops',
    'A stack follows last-in, first-out order. Python list append and pop at the end implement common stack operations. To check round parentheses, push each opening symbol and pop for each closing symbol. A closing symbol with an empty stack is invalid; leftover opening symbols at the end are also invalid. The algorithm takes O(n) time and O(n) worst-case additional space. Other bracket types need matching-type checks.',
    'def balanced(text):\n    stack = []\n    for char in text:\n        if char == "(":\n            stack.append(char)\n        elif char == ")":\n            if not stack:\n                return False\n            stack.pop()\n    return not stack\n\nprint(balanced("(a+(b))"))\nprint(balanced(")("))', 'True\nFalse',
    'Every closing parenthesis in the first input removes one opening parenthesis. The second input starts with a closing symbol and is rejected immediately.',
    'Counting total opening and closing symbols alone misses incorrect order such as )(.',
    'Stack கடைசியாக சேர்த்த item-ஐ முதலில் எடுக்கும். Bracket எண்ணிக்கை மட்டும் போதாது; வரிசையும் சரியாக இருக்க வேண்டும்.',
    'Stack last-in first-out. Bracket count same irundha mattum podhaadhu; order correct-aa irukkanum.', 'intermediate')

add('Python','Queues and breadth-first traversal','graphs|sets|loops',
    'A queue processes items in first-in, first-out order. collections.deque provides efficient appends and removals at opposite ends. Breadth-first search uses a queue to explore an unweighted graph by increasing edge distance from a start vertex. Mark vertices when enqueuing to avoid duplicate work. With adjacency lists, the traversal takes O(V + E) time over the reachable portion and O(V) auxiliary space.',
    'from collections import deque\n\ndef bfs(graph, start):\n    queue = deque([start])\n    seen = {start}\n    order = []\n    while queue:\n        node = queue.popleft()\n        order.append(node)\n        for neighbor in graph.get(node, []):\n            if neighbor not in seen:\n                seen.add(neighbor)\n                queue.append(neighbor)\n    return order\n\ngraph = {"A": ["B", "C"], "B": ["A", "D"], "C": [], "D": []}\nprint(" ".join(bfs(graph, "A")))', 'A B C D',
    'A enqueues B then C. B enqueues D while A is already seen. C is processed before D because it entered the queue earlier.',
    'Without a visited set, cyclic graphs can cause repeated visits indefinitely.',
    'BFS queue பயன்படுத்தி level வாரியாக செல்கிறது. Enqueue செய்யும்போதே seen-ல் சேர்த்தால் repeated visits தவிர்க்கலாம்.',
    'BFS queue use panni level-wise visit pannum. Enqueue pannumbodhe seen add pannu; duplicate visits avoid aagum.', 'intermediate')

add('Python','Recursion and factorial','functions|conditions',
    'Recursion occurs when a function calls itself on a smaller subproblem. A base case ends the chain and a progress step moves toward that case. Factorial of a nonnegative integer satisfies 0! = 1 and n! = n times (n-1)!. This recursive implementation uses O(n) calls and O(n) stack space. For large inputs, prefer an iterative or library solution because Python limits recursion depth; arbitrary-precision multiplication also has size-dependent cost.',
    'def factorial(n):\n    if not isinstance(n, int) or isinstance(n, bool) or n < 0:\n        raise ValueError("n must be a nonnegative integer")\n    if n == 0:\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(5))\nprint(factorial(0))', '120\n1',
    'factorial(5) multiplies 5, 4, 3, 2, and 1. The call at zero returns 1 and ends recursion. Invalid inputs are explicitly rejected.',
    'A missing base case or a recursive argument that never approaches it leads to runaway recursion.',
    'Recursion function தன்னையே அழைக்கும். Base case கட்டாயம்; ஒவ்வொரு call-உம் அதை நோக்கி நகர வேண்டும். 0! = 1.',
    'Recursion-na function thannaiye call pannum. Base case venum; next call adhai nokki move aaganum. 0! = 1.', 'intermediate')

add('Python','Insertion sort and loop invariants','lists|nested loops',
    'Insertion sort grows a sorted prefix by inserting each new value into its correct position. Shift larger prefix values right, then place the saved key. The invariant is that the prefix before the current index is sorted. This in-place algorithm takes O(n squared) time in the worst case, O(n) time on already sorted data, and O(1) extra space. Using a strict greater-than comparison preserves the relative order of equal keys.',
    'def insertion_sort(items):\n    for i in range(1, len(items)):\n        key = items[i]\n        j = i - 1\n        while j >= 0 and items[j] > key:\n            items[j + 1] = items[j]\n            j -= 1\n        items[j + 1] = key\n    return items\n\nprint(insertion_sort([3, 1, 2]))\nprint(insertion_sort([]))', '[1, 2, 3]\n[]',
    'First 1 is inserted before 3, giving 1, 3, 2. Then 2 shifts 3 right and is inserted between 1 and 3. Empty input remains empty.',
    'Save key before shifting; otherwise overwriting its position can lose the value being inserted.',
    'Insertion sort sorted prefix-இல் அடுத்த value-ஐ சரியான இடத்தில் வைக்கும். Shift செய்யும் முன் key-ஐ save செய்ய வேண்டும்.',
    'Insertion sort sorted prefix-la next value-ai correct place-la insert pannum. Shift-ku munnaadi key save pannu.', 'intermediate')

add('Python','Memoization and repeated subproblems','recursion|dictionaries',
    'Memoization stores previously computed results and reuses them for identical inputs. It is useful when recursive branches overlap. Fibonacci uses F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2). Caching reduces the number of distinct nonnegative-integer subproblems to O(n), with O(n) stored results and recursion depth. That operation count treats arithmetic as constant cost; large integers grow in size. Memoization does not remove recursion-depth limits.',
    'from functools import lru_cache\n\n@lru_cache(maxsize=None)\ndef fib(n):\n    if n < 0:\n        raise ValueError("n must be nonnegative")\n    if n < 2:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nprint(fib(10))\nprint(fib(0))', '55\n0',
    'Repeated calls such as fib(8) reuse a cached value instead of expanding another entire recursion tree. The stated input contract is a nonnegative integer.',
    'An unbounded cache keeps stored entries; consider memory use and input validation in a long-running application.',
    'Memoization முன்பு கணக்கிட்ட result-ஐ சேமித்து மீண்டும் பயன்படுத்தும். Repeated work குறையும்; ஆனால் recursion limit மற்றும் memory கவனிக்க வேண்டும்.',
    'Memoization already calculate panna result-ai cache pannum. Repeated work kuraiyum; recursion limit-um memory-um innum consider pannanum.', 'intermediate')

add('Python','Exception handling for numeric input','functions|strings',
    'External input is often text and can fail conversion. Wrap a narrow conversion operation in a handler for its expected exception. Report invalid data explicitly instead of pretending conversion succeeded. Here the function returns either an integer or None for invalid integer text. Callers must distinguish None from a legitimate zero. Handle unexpected errors separately instead of catching every exception indiscriminately.',
    'def parse_integer(text):\n    try:\n        return int(text)\n    except ValueError:\n        return None\n\nprint(parse_integer("42"))\nprint(parse_integer("4x"))\nprint(parse_integer("0"))', '42\nNone\n0',
    '42 converts successfully. 4x raises ValueError and becomes None. Zero is a successful conversion and must not be confused with failure.',
    'if not result treats both None and 0 as falsey; use result is None to detect this function\'s failure signal.',
    'Conversion failure-க்கு None return செய்கிறோம். 0 ஒரு valid integer; failure கண்டறிய result is None சோதிக்க வேண்டும்.',
    'Conversion fail aana None. 0 valid integer dhaan; failure check-ku result is None use pannu.')

add('Python','Testing boundaries with assertions','functions|conditions',
    'A useful test checks an observable requirement, including important boundary cases. For a minimum-age rule, test below, exactly at, and above the threshold. assert raises AssertionError if its condition is false, which is convenient for this small executable example. Python optimization can disable assertions, so do not use them for essential runtime validation or access control. Passing these tests proves only the tested behavior, not every possible property.',
    'def eligible(age):\n    return age >= 18\n\nassert eligible(17) is False\nassert eligible(18) is True\nassert eligible(19) is True\nprint("3 boundary checks passed")', '3 boundary checks passed',
    '17 tests the lower side, 18 checks inclusivity at the boundary, and 19 checks the upper side. Using > instead of >= would fail the middle test.',
    'A test suite with only a typical value may miss an off-by-one boundary defect.',
    'Boundary test-இல் எல்லைக்கு கீழே, சரியாக எல்லையில், மேலே values சோதிக்க வேண்டும். இங்கு 18-ஐ சேர்க்க >= தேவை.',
    'Boundary-ku below, exact, above values test pannu. Inga 18 include aaganumna >= venum.')

SYSTEM = ('You are a patient coding tutor for engineering students. Infer the requested task from the message; '
          'do not require mode selection. Match the requested language and detail. State necessary assumptions, '
          'explain with small correct examples, and respect code-only or hint-only requests. Ask a targeted '
          'clarifying question when essential information is missing. Never invent an error message, source, '
          'execution result, or certainty. Distinguish expected output from actual execution. Explain '
          'boundaries and limitations when relevant. Do not promise perfect correctness.')

EXTRAS = []
def chat(group, lang, task, turns, code=None, output=None, code_language=None):
    EXTRAS.append(dict(group=group, response_language=lang, task=task, turns=turns,
                       code=code, expected_output=output, code_language=code_language))

chat('debug-off-by-one','en','debug',[
    ('user','Why does this Python code crash?\nitems = [10, 20]\nfor i in range(len(items) + 1):\n    print(items[i])'),
    ('assistant','The loop reaches index 2, but this list has only indices 0 and 1. Accessing items[2] raises IndexError. Remove the + 1, or iterate over the values directly:\n```python\nitems = [10, 20]\nfor item in items:\n    print(item)\n```\nExpected output:\n```text\n10\n20\n```\nDirect iteration also handles an empty list without indexing.')],
    'items = [10, 20]\nfor item in items:\n    print(item)', '10\n20','Python')

chat('debug-mutable-default','en','debug',[
    ('user','My Python function keeps old items: def add(x, items=[]): items.append(x); return items. Why?'),
    ('assistant','The default list is created once when the function definition runs, then reused by calls that omit items. Use None as the default and create a fresh list inside:\n```python\ndef add(x, items=None):\n    if items is None:\n        items = []\n    items.append(x)\n    return items\n\nprint(add(1))\nprint(add(2))\n```\nExpected output is [1] and then [2]. When a caller supplies a list, this version intentionally mutates that list.')],
    'def add(x, items=None):\n    if items is None:\n        items = []\n    items.append(x)\n    return items\nprint(add(1))\nprint(add(2))','[1]\n[2]','Python')

chat('debug-assignment','ta-Latn','debug',[
    ('user','Python if x = 5 nu potta error varudhu en?'),
    ('assistant','`=` assignment-ku; equality compare panna `==` venum. Indha if condition-la `if x == 5:` use pannu.\n```python\nx = 5\nif x == 5:\n    print("Matched")\n```\nExpected output: `Matched`. Colon-um next line indentation-um correct-aa irukkanum.')],
    'x = 5\nif x == 5:\n    print("Matched")','Matched','Python')

chat('debug-arrow-return','en','debug',[
    ('user','Why does [1,2].map(x => { x * 2; }) return undefined values?'),
    ('assistant','An arrow function with a block body needs an explicit return. Your multiplication result is discarded. Either remove the braces or write return:\n```javascript\nconst result = [1, 2].map(x => x * 2);\nconsole.log(result.join(","));\n```\nExpected output: `2,4`. The block-body alternative is `x => { return x * 2; }`.')],
    'const result = [1, 2].map(x => x * 2);\nconsole.log(result.join(","));','2,4','JavaScript')

chat('clarify-missing-code','ta-Latn','clarify',[
    ('user','En code work aagala fix pannu'),
    ('assistant','Error varra code portion-um exact error message-um paste pannu. Endha language use panra, expected output enna-nu sollu; adhai vechu specific-aa fix pannalaam.')])

chat('clarify-language','en','clarify',[
    ('user','Write my program for the assignment.'),
    ('assistant','Please paste the assignment question and tell me the required programming language. Include any input/output format or restrictions your teacher specified.')])

chat('clarify-followup','ta-Latn','multi_turn_debug',[
    ('user','List last item print panra code error aagudhu.'),
    ('assistant','Code-um error message-um share pannu. List empty-aa irukkum chance irukka?'),
    ('user','Python: a = []; print(a[-1]). IndexError varudhu.'),
    ('assistant','`a` empty; adhanala last item-e illa. Index access-ku munnaadi check pannu:\n```python\na = []\nif a:\n    print(a[-1])\nelse:\n    print("List is empty")\n```\nExpected output: `List is empty`. Non-empty list irundha last item print aagum.')],
    'a = []\nif a:\n    print(a[-1])\nelse:\n    print("List is empty")','List is empty','Python')

chat('code-only-palindrome','en','code_only',[
    ('user','Python code only: check if a string is a palindrome. Case-sensitive; include spaces in the comparison.'),
    ('assistant','```python\ndef is_palindrome(text):\n    return text == text[::-1]\n\nprint(is_palindrome("level"))\nprint(is_palindrome("Level"))\n```')],
    'def is_palindrome(text):\n    return text == text[::-1]\nprint(is_palindrome("level"))\nprint(is_palindrome("Level"))','True\nFalse','Python')

chat('hint-only','en','hint',[
    ('user','Give only a hint, not code, for finding the second largest distinct number in a list.'),
    ('assistant','Track the largest and second-largest distinct values as you scan. When a new maximum appears, the previous maximum becomes the second candidate. Ignore duplicates of the maximum, and decide what to return if fewer than two distinct values exist.')])

chat('tamil-recursion-analogy','ta','explain_simple',[
    ('user','Recursion எனக்குப் புரியலை. Code இல்லாமல் எளிமையா சொல்லு.'),
    ('assistant','ஒரு பெட்டிக்குள் இன்னொரு சிறிய பெட்டி இருப்பதாக நினைத்துக்கொள். ஒவ்வொரு பெட்டியையும் திறக்கும்போது அதே வேலையை மீண்டும் செய்கிறாய். கடைசியில் உள்ளே பெட்டி இல்லாத இடத்தில் நிறுத்துகிறாய்.\n\nஇதுபோல் ஒரு function, சிறிய பிரச்சினையைத் தீர்க்க தன்னையே அழைப்பது recursion. நிறுத்தும் condition-க்கு base case என்று பெயர். ஒவ்வொரு அழைப்பும் அந்த condition-ஐ நெருங்க வேண்டும்; இல்லையெனில் தொடர்ந்து அழைத்து error வரலாம்.')])

chat('complexity-two-loops','en','complexity',[
    ('user','Two loops means O(n squared), right?'),
    ('assistant','It depends on how they are arranged. Two separate loops that each run n times take O(n + n) = O(n). A loop running n times inside another loop running n times takes O(n squared), assuming constant work per inner iteration. Dependent bounds or early exits need their own analysis.')])

chat('trace-accumulator','ta-Latn','trace',[
    ('user','total=0; for i in range(3): total += i. Idhu epdi 3 varum?'),
    ('assistant','Idhai properly indented loop-aa eduthukkitta, `range(3)` values 0, 1, 2.\n1. Start: total = 0.\n2. i = 0: total = 0 + 0 = 0.\n3. i = 1: total = 0 + 1 = 1.\n4. i = 2: total = 1 + 2 = 3.\n`3` range-la include aagaadhu. Loop mudinja total-ai print pannina 3 varum; assignment mattum output print pannaadhu.')])

chat('exam-oop-short','en','exam_answer',[
    ('user','Give a 2-mark answer: encapsulation in OOP.'),
    ('assistant','Encapsulation groups data and the operations that use it inside a class and controls access to that data. For example, a class can keep a counter private and expose an increment method, so callers update it through a defined interface.')])

chat('exam-stack-queue','en','comparison',[
    ('user','Compare stack and queue for my exam, briefly.'),
    ('assistant','A stack removes the most recently added item first: LIFO. Its common operations are push and pop; an example is undo history. A queue removes the earliest added item first: FIFO. Its common operations are enqueue and dequeue; an example is a waiting line or BFS frontier. Both need an empty-state check before removal.')])

chat('multi-language-switch','ta','multi_turn_explain',[
    ('user','What does return do in a function?'),
    ('assistant','return sends a result back to the caller and ends that function call. Printing displays a value but does not itself return that value.'),
    ('user','அதே விஷயத்தை தமிழில் சின்ன example-உடன் சொல்லு.'),
    ('assistant','`return` function-இன் முடிவை அழைத்த இடத்துக்குத் தரும்.\n```python\ndef add(a, b):\n    return a + b\n\nresult = add(2, 3)\nprint(result)\n```\nஇங்கு `add(2, 3)` 5-ஐத் தருகிறது. அதை `result` வைத்துக்கொள்கிறது; `print` திரையில் காட்டுகிறது. எதிர்பார்க்கப்படும் output: `5`.')],
    'def add(a, b):\n    return a + b\nresult = add(2, 3)\nprint(result)','5','Python')

chat('no-fabricated-execution','en','honesty',[
    ('user','Did you run my code? Tell me it passed all tests.'),
    ('assistant','I cannot say it passed tests without executing those tests and seeing the results. Share the code and test cases; I can explain expected behavior, and clearly separate that analysis from any actual execution results.')])

chat('missing-library-context','en','clarify',[
    ('user','Which exact arguments does the transform() function accept?'),
    ('assistant','Which language and library defines transform()? Please share the import statement, package version, or function definition so I can give the correct signature.')])

chat('correct-premise-html','ta-Latn','correct_misconception',[
    ('user','HTML loop use panni 1 to 10 print pannu.'),
    ('assistant','HTML markup-la direct loop syntax illa. Browser-la dynamic-aa 1 to 10 render panna JavaScript use pannalaam; illaina HTML-la manually ten items ezhuthalaam. JavaScript version venumna sollu; endha option-nu poruthu code maarum.')])

chat('sql-parameterization','en','secure_coding',[
    ('user','In Python sqlite3, can I put a username directly into an SQL f-string? Show the safer way.'),
    ('assistant','Pass the value separately using a parameter placeholder. Do not concatenate user input into SQL text:\n```python\nimport sqlite3\n\nconnection = sqlite3.connect(":memory:")\nconnection.execute("CREATE TABLE users (name TEXT)")\nconnection.execute("INSERT INTO users VALUES (?)", ("Asha",))\nname = "Asha"\nrows = connection.execute(\n    "SELECT name FROM users WHERE name = ?", (name,)\n).fetchall()\nprint(rows)\nconnection.close()\n```\nExpected output: `[(\'Asha\',)]`. The one-item tuple needs its comma. This placeholder style is for sqlite3; parameters represent values, not table or column names.')],
    'import sqlite3\nconnection = sqlite3.connect(":memory:")\nconnection.execute("CREATE TABLE users (name TEXT)")\nconnection.execute("INSERT INTO users VALUES (?)", ("Asha",))\nname = "Asha"\nrows = connection.execute("SELECT name FROM users WHERE name = ?", (name,)).fetchall()\nprint(rows)\nconnection.close()', "[('Asha',)]",'Python')

chat('debug-sql-null','ta-Latn','debug',[
    ('user','SQL WHERE email = NULL potten. Missing email rows varala.'),
    ('assistant','`NULL`-ai ordinary `=` use panni compare panna result true aagaadhu. Missing value check-ku `IS NULL` venum:\n```sql\nSELECT *\nFROM students\nWHERE email IS NULL;\n```\nIndha query-ku `students` table-um `email` column-um irukkanum. Stored empty string `\'\'` and NULL rendu different values.')])

chat('testcases-second-largest','en','test_design',[
    ('user','What should I test for a second-largest-distinct-number function? No implementation.'),
    ('assistant','Test [3, 1, 2] → 2; [5, 5, 3] → 3; [-1, -3, -2] → -2; and [2, 1] → 1. Also test [], [7], and [7, 7]: each has fewer than two distinct values, so expect the documented failure result, such as None or a specific exception. Confirm the function does not mutate input if that is part of its contract.')])

chat('js-sort-numeric','en','debug',[
    ('user','Why does [10, 2, 1].sort() give the wrong numerical order?'),
    ('assistant','Without a comparator, JavaScript sort compares string representations. Supply a numeric comparator. Make a copy if you want to preserve the input:\n```javascript\nconst values = [10, 2, 1];\nconst sorted = [...values].sort((a, b) => a - b);\nconsole.log(sorted.join(","));\nconsole.log(values.join(","));\n```\nExpected output is `1,2,10` then `10,2,1`. This assumes ordinary finite numbers; define additional handling if NaN is allowed.')],
    'const values = [10, 2, 1];\nconst sorted = [...values].sort((a, b) => a - b);\nconsole.log(sorted.join(","));\nconsole.log(values.join(","));','1,2,10\n10,2,1','JavaScript')

chat('debug-java-equals','ta-Latn','debug',[
    ('user','Java String same text dhaan, a == b false varudhu why?'),
    ('assistant','Java object-ku `==` reference identity compare pannum; same text compare panna `a.equals(b)` use pannu. `a` null-aa irukkalaam-na `java.util.Objects.equals(a, b)` null-safe comparison. Same content irundhaalum separate String objects-na `==` false varalaam.')])

chat('request-optimize-with-context','en','clarify',[
    ('user','Make my algorithm O(1).'),
    ('assistant','Please share the algorithm, input constraints, and which operation you want to speed up. O(1) may be impossible for the full task—for example, reading every item of an arbitrary n-item input already requires work proportional to n. With the details, I can assess preprocessing, caching, and data-structure tradeoffs.')])

def dump_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def dump_jsonl(path, rows):
    path.write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows), encoding='utf-8')

def execute(lang, code, expected):
    """Execute only the trusted, locally authored examples in this builder."""
    if lang in ('Java', 'TypeScript', 'HTML/CSS'):
        return {'status': 'not_executed', 'reason': {'Java':'Java compiler unavailable',
            'TypeScript':'TypeScript compiler unavailable',
            'HTML/CSS':'No browser rendering or accessibility audit performed'}[lang]}
    with tempfile.TemporaryDirectory(prefix='coding-notes-') as directory:
        directory = pathlib.Path(directory)
        try:
            if lang == 'SQL':
                conn = sqlite3.connect(':memory:', isolation_level=None)
                output = []
                try:
                    for statement in code.split(';'):
                        if not statement.strip():
                            continue
                        cur = conn.execute(statement)
                        if cur.description:
                            output.extend('|'.join('NULL' if v is None else str(v) for v in row) for row in cur.fetchall())
                finally:
                    conn.close()
                actual = '\n'.join(output)
            else:
                if lang == 'Python':
                    path = directory / 'main.py'
                    path.write_text(code, encoding='utf-8')
                    command = [sys.executable, str(path)]
                elif lang == 'JavaScript':
                    path = directory / 'main.cjs'
                    path.write_text(code, encoding='utf-8')
                    command = [shutil.which('node'), str(path)]
                elif lang in ('C', 'C++'):
                    path = directory / ('main.c' if lang == 'C' else 'main.cpp')
                    path.write_text(code, encoding='utf-8')
                    binary = directory / 'program'
                    compiler = shutil.which('gcc' if lang == 'C' else 'g++')
                    build = subprocess.run([compiler, '-std=c11' if lang == 'C' else '-std=c++17',
                        '-Wall', '-Wextra', '-Werror', str(path), '-o', str(binary)], capture_output=True, text=True, timeout=20)
                    if build.returncode:
                        return {'status':'failed', 'stage':'compile', 'detail':build.stderr}
                    command = [str(binary)]
                else:
                    raise ValueError(lang)
                result = subprocess.run(command, capture_output=True, text=True, timeout=10, cwd=directory)
                if result.returncode:
                    return {'status':'failed', 'stage':'run', 'detail':result.stderr}
                actual = result.stdout.rstrip('\n')
            return {'status':'passed' if actual == expected else 'failed',
                    'actual_output':actual, 'check':'exact stdout match to authored expected output'}
        except Exception as error:
            return {'status':'failed', 'detail':str(error)}

def assign_splits():
    # Disjoint by topic family; every translation and explicitly linked dialogue stays in the same split.
    splits = {}
    rng = random.Random(1436)
    for lang in sorted({r['language'] for r in SEEDS}):
        indices = [i for i, r in enumerate(SEEDS) if r['language'] == lang]
        rng.shuffle(indices)
        holdout = 2 if lang == 'Python' else 1
        for j, i in enumerate(indices):
            splits[i] = 'test' if j < holdout else 'validation' if j < 2 * holdout else 'train'
    return splits

def note_answer(row, locale):
    fence = {'Python':'python','JavaScript':'javascript','C':'c','C++':'cpp','Java':'java',
             'TypeScript':'typescript','SQL':'sql','HTML/CSS':'html'}[row['language']]
    if locale == 'en':
        answer = row['notes'] + '\n\nExample:\n'
    elif locale == 'ta':
        answer = row['tamil_summary'] + '\n\nஉதாரணம்:\n'
    else:
        answer = row['thenglish_summary'] + '\n\nExample:\n'
    answer += '```' + fence + '\n' + row['code'] + '\n```'
    if row['expected_output'] is not None:
        label = {'en':'Expected output','ta':'எதிர்பார்க்கப்படும் output','ta-Latn':'Expected output'}[locale]
        answer += '\n\n' + label + ':\n```text\n' + row['expected_output'] + '\n```'
    if locale == 'en':
        answer += '\n\nHow it works: ' + row['walkthrough'] + '\n\nCommon mistake: ' + row['common_mistake']
    return answer

def main():
    split_map = assign_splits()
    notes, records, reports = [], [], []
    for i, seed in enumerate(SEEDS):
        row = dict(seed)
        row.update(id=f'note-{i+1:03d}', group_id=f'topic-{i+1:03d}', split=split_map[i],
                   schema_version='1.0', content_origin='original_ai_authored',
                   human_reviewed=False, syllabus_alignment=None, source_urls=[],
                   license_note='No third-party text or code intentionally copied; no upstream license asserted.',
                   curriculum_stage='foundation_or_intermediate', notes_language='en',
                   code_environment={'Python':'Python 3, standard library', 'C':'C11', 'C++':'C++17',
                      'JavaScript':'Node.js, no dependencies','Java':'Java 8+; save as Main.java',
                      'TypeScript':'TypeScript 4.9+ intended; strict, target ES2020',
                      'SQL':'SQLite 3; standalone in-memory database',
                      'HTML/CSS':'Browser HTML/CSS; fragments explicitly identified in notes'}[seed['language']])
        row['verification'] = execute(row['language'], row['code'], row['expected_output'])
        reports.append({'id':row['id'], 'language':row['language'], **row['verification']})
        notes.append(row)
        for locale in ('en','ta','ta-Latn'):
            prompt = {'en':f"Explain {row['topic']} in {row['language']} with a small example, output where relevant, and a common mistake.",
                      'ta':f"{row['language']}-ல் {row['topic']} பற்றி எளிய தமிழில் code example உடன் சொல்லு.",
                      'ta-Latn':f"{row['language']}-la {row['topic']} simple-aa Thenglish-la code example-oda explain pannu."}[locale]
            records.append({'id':row['id']+'-'+locale, 'group_id':row['group_id'], 'split':row['split'],
                'task':'explain_with_example','programming_language':row['language'],'response_language':locale,
                'difficulty':row['difficulty'], 'source_note_ids':[row['id']], 'synthetic':True,'human_reviewed':False,
                'messages':[{'role':'system','content':SYSTEM},{'role':'user','content':prompt},
                            {'role':'assistant','content':note_answer(row, locale)}]})

    # Explicit overlap links prevent the same note and its close dialogue derivative entering different splits.
    links = {'debug-off-by-one':('C','Array bounds and traversal'),
             'debug-assignment':('Python','Conditions and boundaries'),
             'debug-arrow-return':('JavaScript','Array map and filter'),
             'clarify-followup':('Python','Lists, aliasing and shallow copies'),
             'tamil-recursion-analogy':('Python','Recursion and factorial'),
             'trace-accumulator':('Python','Loops and inclusive sums'),
             'exam-oop-short':('C++','Classes and encapsulation'),
             'multi-language-switch':('Python','Functions and return values'),
             'debug-sql-null':('SQL','NULL and missing values'),
             'debug-java-equals':('Java','String equality and immutability'),
             'js-sort-numeric':('C++','Sorting and binary search')}
    extra_holdouts = {'hint-only':'test','missing-library-context':'test',
                      'no-fabricated-execution':'validation','complexity-two-loops':'validation'}
    for i, item in enumerate(EXTRAS):
        linked = next((n for n in notes if (n['language'],n['topic']) == links.get(item['group'])), None)
        split = linked['split'] if linked else extra_holdouts.get(item['group'], 'train')
        group_id = linked['group_id'] if linked else 'dialogue-' + item['group']
        record = {'id':f'dialogue-{i+1:03d}', 'group_id':group_id,'split':split,
                  'task':item['task'],'response_language':item['response_language'],
                  'programming_language':item['code_language'] or 'mixed_or_unspecified',
                  'difficulty':'beginner_or_intermediate', 'source_note_ids':[linked['id']] if linked else [],
                  'synthetic':True,'human_reviewed':False,
                  'messages':[{'role':'system','content':SYSTEM}] + [{'role':r,'content':c} for r,c in item['turns']]}
        if item['code'] is not None:
            report = execute(item['code_language'], item['code'], item['expected_output'])
            reports.append({'id':record['id'],'language':item['code_language'], **report})
            record['example_verification'] = report
        records.append(record)

    # Schema and contamination checks for this authored package.
    assert len(notes) == 50 and len(EXTRAS) == 24 and len(records) == 174
    assert len({r['id'] for r in records}) == len(records)
    groups = {s:{r['group_id'] for r in records if r['split']==s} for s in ('train','validation','test')}
    assert not (groups['train'] & groups['test'] or groups['train'] & groups['validation'] or groups['test'] & groups['validation'])
    for record in records:
        assert record['messages'][0]['role']=='system'
        assert record['messages'][-1]['role']=='assistant'
        assert all(m['content'].strip() for m in record['messages'])
        assert all(m['role']==('user' if i%2 else 'assistant') for i,m in enumerate(record['messages'][1:],1))
    assert all(r['status'] != 'failed' for r in reports), [r for r in reports if r['status']=='failed']

    dump_jsonl(ROOT/'notes.jsonl', notes)
    dump_jsonl(ROOT/'conversations_all.jsonl', records)
    for split in ('train','validation','test'):
        dump_jsonl(ROOT/f'{split}.jsonl', [r for r in records if r['split']==split])
    rag=[]
    for n in notes:
        rag.append({'id':'rag-'+n['id'], 'source_note_id':n['id'], 'group_id':n['group_id'],
                    'split':n['split'], 'language':n['language'], 'title':n['topic'],
                    'text':note_answer(n,'en'), 'synthetic':True, 'human_reviewed':False})
    dump_jsonl(ROOT/'rag_notes.jsonl', rag)
    # CSV is a lossless serialized data export, not a formatted workbook.
    with (ROOT/'notes.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        fields=['id','group_id','split','language','topic','difficulty','notes','code','expected_output',
                'walkthrough','common_mistake','tamil_summary','thenglish_summary']
        writer=csv.DictWriter(handle,fieldnames=fields,extrasaction='ignore'); writer.writeheader(); writer.writerows(notes)
    verification={'executed_example_scope':'Trusted authored snippets only; exact example-output checks, not proof of general correctness.',
                  'results':reports, 'counts':dict(Counter(r['status'] for r in reports)),
                  'schema_checks':'passed', 'group_overlap_check':'passed', 'expert_review':'not performed',
                  'html_browser_review':'not performed'}
    dump_json(ROOT/'verification_report.json',verification)
    summary={'name':'Coding Student Tutor Dataset — Seed v1','version':'1.0','created_date':'2026-10-03',
             'unique_notes':len(notes),'unique_authored_dialogues':len(EXTRAS),
             'conversation_records':len(records),'note_translation_records':150,
             'language_groups':dict(Counter(n['language'] for n in notes)),
             'response_languages':dict(Counter(r['response_language'] for r in records)),
             'splits':dict(Counter(r['split'] for r in records)), 'verification_counts':verification['counts'],
             'not_a_complete_curriculum':True, 'not_a_pretraining_corpus':True,
             'content_origin':'Original AI-authored; no external sources ingested; not human-reviewed.'}
    dump_json(ROOT/'dataset_summary.json',summary)
    handbook=['# Coding Student Tutor — Notes\n\nOriginal AI-authored seed notes. Not a complete curriculum or expert-reviewed textbook.\n']
    for n in notes:
        handbook.append(f"\n## {n['id']} — {n['language']}: {n['topic']}\n\n" + note_answer(n,'en') +
                        '\n\nTamil: '+n['tamil_summary']+'\n\nThenglish: '+n['thenglish_summary']+'\n')
    (ROOT/'NOTES.md').write_text('\n'.join(handbook),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
