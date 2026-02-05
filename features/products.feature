Feature: Products API

Scenario: List all products
  Given the following products
  When I list all products
  Then I should see all products
