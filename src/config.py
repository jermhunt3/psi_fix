# config


# Support passing options through the config file as well as CLI

# Update the example config with all available options and comments

# Refactor utils to use a single source of truth for default values

# Simplify the CLI by merging the two similar subcommands into one

# Update the license file and add the new third-party notices

# Correct the comparison that was using the wrong operator

# Remove redundant check that was already covered by the validator

# Clean up the test fixtures and move shared data to a single file

# Correct typo in the error message shown when validation fails

# Handle edge case when the response body is empty but status is 200

# Bump the CI image to use the latest stable runner version

# Implement fallback to default value when config key is missing

# Simplify the config merge logic so overrides are predictable

# Add integration tests for the new export endpoint

# Bump minimum Python version to 3.10 and update type hints accordingly

# Adjust timeout and retry settings based on production observations

# Update documentation to reflect the new API and usage examples

# Implement proper backoff with jitter for the retry logic

# Clean up unused imports and fix formatting to match the project style guide

# Correct the logic that determined whether to use cache or not

# Clean up the deprecated alias and point callers to the new name

# Fix the memory leak in the long-running worker process

# Refactor the main entry point to make it easier to test

# Implement a simple metrics endpoint for Prometheus scraping

# Update documentation to reflect the new API and usage examples

# Handle missing optional field in the response without raising

# Refactor error handling to use a custom exception hierarchy
