# Python Basket Testing Project

## Overview
This project demonstrates basic software testing concepts through a simple shopping basket application implemented in Python.

The project focuses on validating basket operations and verifying expected behavior using automated unit tests.

## Objectives
- Practice writing automated test cases.
- Validate basket item operations.
- Test quantity boundaries.
- Verify price calculations.
- Test invalid inputs and error handling.
- Understand the role of automated testing in software quality assurance.

## Features
- Add items to the basket.
- Increase item quantities.
- Decrease item quantities.
- Remove items when their quantity reaches zero.
- Enforce a maximum quantity of five per item.
- Calculate the total basket price.
- Validate product names and prices.

## Technologies
- Python 3.12
- unittest
- Visual Studio Code

## Project Structure

```text
python-basket-testing/
├── basket.py
├── test_basket.py
├── README.md
└── .gitignore
```

## How to Run the Tests

Make sure Python 3.12 is installed.

Run the following command from the project directory:

```bash
python test_basket.py
```

Alternatively, on Windows:

```powershell
py -3.12 test_basket.py
```

The test suite uses Python's built-in `unittest` framework, so no third-party testing package is required.

## Test Coverage

The automated tests cover the following scenarios:

| Test Case | Description |
|---|---|
| Add Item | Verify that an item can be added successfully. |
| Increase Quantity | Verify that an item's quantity can be increased. |
| Decrease Quantity | Verify that an item's quantity can be decreased. |
| Remove Item | Verify that an item is removed when its quantity reaches zero. |
| Maximum Quantity | Verify that the maximum quantity limit is enforced. |
| Invalid Price | Verify that invalid product prices are rejected. |
| Total Price | Verify that the basket total is calculated correctly. |

## Important Note
This is an educational project designed to practice automated testing. It tests a sample basket implementation and does not interact with the actual Snapfood application.

## Author
Computer Engineering Student | Aspiring QA Engineer