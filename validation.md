# Validation: expense-category-matcher

**6 tests passed, 0 failed.** Lint: `All checks passed!`

## Feature Evidence

```
$ catmatch classify "United Airlines flight to SFO"
Travel (confidence: 0.125)
Keywords: flight
```
- Flight keyword matched category "Travel" ✓

```
$ catmatch classify "AWS monthly bill and GitHub subscription"
Software (confidence: 0.286)
Keywords: aws, github
```
- Two keywords matched → confidence 2/7=0.286 ✓

```
$ catmatch classify "miscellaneous item"
No category matched
```
- No keywords → empty result ✓
