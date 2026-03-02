## **Help**

**run it**

``` bash
pip install -e ".[dev]"
```

**test it**

``` bash
python -m src.scripts.work
```

---

## **Help**

- I would start by exploring `src.helpers`.

- I used a new technique.
  - It's called a discriminated union. It's a powerful technique and with it, we can narrow types and handle failures explicity
  - I would look at `src.helpers.utils.verify_file.py` to see a short version of it.

- An example of a discriminated union in action:
  - look at `src.pipeline.utils.get_systems` (focusing on the classes)
    - the first class where `success = True` returns the object we want
    - the rest where `success = False` returns a reason and some additional data in some cases
    - now check out `src.scripts.work.py` → the function `load_systems` starting on `line 24`
      - this is where I use it
        - I get the result and check the success property (`line 27`), which all the possible results have.
          - Due to the discriminated union, python knows that when `success = False`, there's a reason.
          - We can branch off and handle each case appropriately.
          - By matching a reason, python will know exactly which result (FailureResultA, FailureResultB...) the function returned, since all the reasons are unique.
            - We then have access to the specific data defined for that type/class.
          - On `line 40`, `success = True` and there's only one possible result where that's true, so python knows that `systems` was returned in the result.
          - All of this has autocomplete, so if on `line 40`, you delete everything in the brackets and press `"`, you should see the two properties that are available be suggested... same with each `case` in the `match` block.
          - Try deleting `line 38` → you should see an error. `sys.exit()` has the same effect as `return` in the sense that types can be narrowed. When you delete `line 38`, there's nothing stopping the result from being any of the failure cases when we reach `line 40`. With the `sys.exit()` or a `return`, then no matter what, when `success = False` and we enter the `if` block, the rest of the code after that block won't be executed, so if that code is executed, it's guaranteed that `success = True` and we'll have the attached result.

- Why did I do the discriminated union stuff?
  - in an inner function, rather than print/log stuff there and throw an exception, and then in the outer function, have a try/except block to handle that (or more if we want to handle different failure cases / exceptions differently), and look through the code to see if we already printed/logged the information or not, we can use this pattern. There's no need for a bunch of try/except blocks, we have fine-grained control over how we want to handle failures and what information we pass along with each case, and we can allow the caller / outer functions to handle the printing/logging when necessary since we can pass all the necessary information up through the chain. As of right now, I haven't printed/logged anything in the inner functions, literally only in the one script, and the failure messages have plenty of useful information.
