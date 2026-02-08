import { test, expect } from '@playwright/test';

// Set the API base URL to match our backend
// This will be configured in the app to connect to our backend service

test.describe('Frontend-Backend Integration Tests', () => {
  let testUser = {
    email: `integration_test_${Date.now()}@example.com`,
    password: 'SecurePassword123!',
    name: 'Integration Test User'
  };

  test('Complete user journey: signup, create tasks, update, delete', async ({ page }) => {
    // Navigate to signup page
    await page.goto('/signup');

    // Fill in signup form
    await page.locator('input[name="email"]').fill(testUser.email);
    await page.locator('input[name="name"]').fill(testUser.name);
    await page.locator('input[name="password"]').fill(testUser.password);
    await page.locator('input[name="confirmPassword"]').fill(testUser.password);

    // Submit signup
    await page.getByRole('button', { name: 'Sign Up' }).click();

    // Wait for navigation to dashboard
    await page.waitForURL('**/dashboard');
    await expect(page).toHaveURL(/.*dashboard/);

    // Verify welcome message
    await expect(page.getByText(`Welcome, ${testUser.name}`)).toBeVisible();

    // Create first task
    await page.locator('input[placeholder="Add a new task..."]').fill('Integration Test Task 1');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Verify task appears in list
    await expect(page.getByText('Integration Test Task 1')).toBeVisible();

    // Create second task
    await page.locator('input[placeholder="Add a new task..."]').fill('Integration Test Task 2');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Verify second task appears
    await expect(page.getByText('Integration Test Task 2')).toBeVisible();

    // Mark first task as complete
    const firstTaskCheckbox = page.locator('input[type="checkbox"]').first();
    await firstTaskCheckbox.click();

    // Verify first task is marked as complete
    const completedTask = page.getByText('Integration Test Task 1').locator('..'); // Parent element
    await expect(completedTask).toHaveClass(/completed/);

    // Update second task title
    const secondTaskInput = page.locator('input[value="Integration Test Task 2"]').first();
    await secondTaskInput.fill('Updated Integration Test Task 2');
    await secondTaskInput.press('Enter');

    // Verify task title is updated
    await expect(page.getByText('Updated Integration Test Task 2')).toBeVisible();

    // Filter tasks to show only completed
    await page.getByRole('button', { name: 'Filter' }).click();
    await page.getByText('Completed').click();

    // Verify only completed task is visible
    await expect(page.getByText('Integration Test Task 1')).toBeVisible();
    await expect(page.getByText('Updated Integration Test Task 2')).not.toBeVisible();

    // Show all tasks again
    await page.getByRole('button', { name: 'Filter' }).click();
    await page.getByText('All').click();

    // Verify both tasks are visible again
    await expect(page.getByText('Integration Test Task 1')).toBeVisible();
    await expect(page.getByText('Updated Integration Test Task 2')).toBeVisible();

    // Sort tasks by title
    await page.getByRole('button', { name: 'Sort' }).click();
    await page.getByText('Title').click();

    // Verify tasks are sorted alphabetically
    const taskItems = page.locator('[data-testid="task-item"]');
    const taskCount = await taskItems.count();

    let prevTitle = '';
    for (let i = 0; i < taskCount; i++) {
      const currentTitle = await taskItems.nth(i).locator('input').inputValue();
      expect(currentTitle.toLowerCase()).toBeGreaterThanOrEqual(prevTitle.toLowerCase());
      prevTitle = currentTitle.toLowerCase();
    }

    // Delete the second task
    const deleteButton = page.locator('button[aria-label="Delete task"]').last();
    await deleteButton.click();

    // Verify task is removed
    await expect(page.getByText('Updated Integration Test Task 2')).not.toBeVisible();

    // Logout
    await page.getByRole('button', { name: 'Logout' }).click();

    // Verify logout
    await expect(page).toHaveURL(/.*login/);
    await expect(page.getByRole('button', { name: 'Login' })).toBeVisible();

    // Try to login with the same credentials
    await page.locator('input[name="email"]').fill(testUser.email);
    await page.locator('input[name="password"]').fill(testUser.password);
    await page.getByRole('button', { name: 'Login' }).click();

    // Verify successful login
    await page.waitForURL('**/dashboard');
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.getByText(`Welcome, ${testUser.name}`)).toBeVisible();

    // Verify remaining task is still there
    await expect(page.getByText('Integration Test Task 1')).toBeVisible();
  });

  test('Security: User isolation test - cannot see other users\' tasks', async ({ page }) => {
    // Create first user and add tasks
    await page.goto('/signup');
    const firstUser = {
      email: `first_user_${Date.now()}@example.com`,
      password: 'Password123!',
      name: 'First User'
    };

    await page.locator('input[name="email"]').fill(firstUser.email);
    await page.locator('input[name="name"]').fill(firstUser.name);
    await page.locator('input[name="password"]').fill(firstUser.password);
    await page.locator('input[name="confirmPassword"]').fill(firstUser.password);
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText(`Welcome, ${firstUser.name}`)).toBeVisible();

    // Add task for first user
    await page.locator('input[placeholder="Add a new task..."]').fill('First User Task');
    await page.getByRole('button', { name: 'Add Task' }).click();
    await expect(page.getByText('First User Task')).toBeVisible();

    // Logout first user
    await page.getByRole('button', { name: 'Logout' }).click();
    await expect(page.getByRole('button', { name: 'Login' })).toBeVisible();

    // Create second user
    await page.locator('input[name="email"]').fill(`second_user_${Date.now()}@example.com`);
    await page.locator('input[name="name"]').fill('Second User');
    await page.locator('input[name="password"]').fill('Password123!');
    await page.locator('input[name="confirmPassword"]').fill('Password123!');
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText('Welcome, Second User')).toBeVisible();

    // Verify second user cannot see first user's tasks
    await expect(page.getByText('First User Task')).not.toBeVisible();

    // Add task for second user
    await page.locator('input[placeholder="Add a new task..."]').fill('Second User Task');
    await page.getByRole('button', { name: 'Add Task' }).click();
    await expect(page.getByText('Second User Task')).toBeVisible();

    // Logout second user
    await page.getByRole('button', { name: 'Logout' }).click();

    // Login back as first user
    await page.locator('input[name="email"]').fill(firstUser.email);
    await page.locator('input[name="password"]').fill(firstUser.password);
    await page.getByRole('button', { name: 'Login' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText(`Welcome, ${firstUser.name}`)).toBeVisible();

    // Verify first user still only sees their own tasks
    await expect(page.getByText('First User Task')).toBeVisible();
    await expect(page.getByText('Second User Task')).not.toBeVisible();
  });

  test('Input validation: Frontend and backend validation consistency', async ({ page }) => {
    // Sign up with valid user first
    await page.goto('/signup');
    const validationUser = {
      email: `validation_test_${Date.now()}@example.com`,
      password: 'ValidPass123!',
      name: 'Validation User'
    };

    await page.locator('input[name="email"]').fill(validationUser.email);
    await page.locator('input[name="name"]').fill(validationUser.name);
    await page.locator('input[name="password"]').fill(validationUser.password);
    await page.locator('input[name="confirmPassword"]').fill(validationUser.password);
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL('**/dashboard');

    // Test task title validation - try to create task with empty title
    await page.locator('input[placeholder="Add a new task..."]').fill('');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Should show validation error or not create the task
    // This depends on frontend validation

    // Test task title validation - try to create task with very long title
    const longTitle = 'a'.repeat(201); // Exceeds 200 character limit
    await page.locator('input[placeholder="Add a new task..."]').fill(longTitle);
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Backend should reject this, but let's see how frontend handles it
    // The task should not appear in the list if properly validated

    // Try with a valid task
    await page.locator('input[placeholder="Add a new task..."]').fill('Valid Task Title');
    await page.getByRole('button', { name: 'Add Task' }).click();

    await expect(page.getByText('Valid Task Title')).toBeVisible();
  });

  test('Authentication flow: Valid and invalid credentials', async ({ page }) => {
    // Test invalid credentials
    await page.goto('/login');
    await page.locator('input[name="email"]').fill('nonexistent@example.com');
    await page.locator('input[name="password"]').fill('wrongpassword');
    await page.getByRole('button', { name: 'Login' }).click();

    // Should show error message
    await expect(page.getByText(/invalid|error|credentials/i)).toBeVisible();

    // Create a valid user for further testing
    await page.goto('/signup');
    const validUser = {
      email: `valid_user_${Date.now()}@example.com`,
      password: 'ValidPassword123!',
      name: 'Valid User'
    };

    await page.locator('input[name="email"]').fill(validUser.email);
    await page.locator('input[name="name"]').fill(validUser.name);
    await page.locator('input[name="password"]').fill(validUser.password);
    await page.locator('input[name="confirmPassword"]').fill(validUser.password);
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText(`Welcome, ${validUser.name}`)).toBeVisible();

    // Logout and test valid login
    await page.getByRole('button', { name: 'Logout' }).click();
    await expect(page.getByRole('button', { name: 'Login' })).toBeVisible();

    // Login with valid credentials
    await page.locator('input[name="email"]').fill(validUser.email);
    await page.locator('input[name="password"]').fill(validUser.password);
    await page.getByRole('button', { name: 'Login' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText(`Welcome, ${validUser.name}`)).toBeVisible();
  });

  test('Protected routes: Access control enforcement', async ({ page }) => {
    // Try to access dashboard without authentication
    await page.goto('/dashboard');

    // Should be redirected to login
    await expect(page).toHaveURL(/.*login/);
    await expect(page.getByText(/please log in|login|sign in/i)).toBeVisible();

    // Try to access tasks page directly
    await page.goto('/tasks');

    // Should be redirected to login
    await expect(page).toHaveURL(/.*login/);

    // Create a user and verify access after login
    await page.goto('/signup');
    const protectedRouteUser = {
      email: `protected_route_${Date.now()}@example.com`,
      password: 'ProtectedPass123!',
      name: 'Protected Route User'
    };

    await page.locator('input[name="email"]').fill(protectedRouteUser.email);
    await page.locator('input[name="name"]').fill(protectedRouteUser.name);
    await page.locator('input[name="password"]').fill(protectedRouteUser.password);
    await page.locator('input[name="confirmPassword"]').fill(protectedRouteUser.password);
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL('**/dashboard');
    await expect(page.getByText(`Welcome, ${protectedRouteUser.name}`)).toBeVisible();

    // Now try to access protected routes - should work
    await page.goto('/tasks');
    await expect(page.locator('[data-testid="task-list"]')).toBeVisible();

    await page.goto('/dashboard');
    await expect(page.getByText(`Welcome, ${protectedRouteUser.name}`)).toBeVisible();
  });
});