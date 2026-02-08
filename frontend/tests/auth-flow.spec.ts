import { test, expect } from '@playwright/test';

test.describe('Authentication Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('should allow user to sign up, login, and logout', async ({ page }) => {
    // Navigate to sign up page
    await page.getByRole('link', { name: 'Sign Up' }).click();

    // Fill in sign up form
    await page.locator('input[name="email"]').fill('testuser@example.com');
    await page.locator('input[name="name"]').fill('Test User');
    await page.locator('input[name="password"]').fill('password123');
    await page.locator('input[name="confirmPassword"]').fill('password123');

    // Submit sign up
    await page.getByRole('button', { name: 'Sign Up' }).click();

    // Verify successful sign up and redirect to dashboard
    await expect(page).toHaveURL(/\/dashboard/);
    await expect(page.getByText('Welcome, Test User')).toBeVisible();

    // Log out
    await page.getByRole('button', { name: 'Logout' }).click();

    // Verify logout
    await expect(page.getByRole('link', { name: 'Login' })).toBeVisible();

    // Now test login
    await page.locator('input[name="email"]').fill('testuser@example.com');
    await page.locator('input[name="password"]').fill('password123');
    await page.getByRole('button', { name: 'Login' }).click();

    // Verify successful login
    await expect(page).toHaveURL(/\/dashboard/);
    await expect(page.getByText('Welcome, Test User')).toBeVisible();
  });

  test('should show validation errors for invalid sign up', async ({ page }) => {
    await page.getByRole('link', { name: 'Sign Up' }).click();

    // Submit empty form
    await page.getByRole('button', { name: 'Sign Up' }).click();

    // Check for validation errors
    await expect(page.getByText('Email is required')).toBeVisible();
    await expect(page.getByText('Name is required')).toBeVisible();
    await expect(page.getByText('Password is required')).toBeVisible();
  });

  test('should show error for invalid login credentials', async ({ page }) => {
    // Fill in invalid login credentials
    await page.locator('input[name="email"]').fill('nonexistent@example.com');
    await page.locator('input[name="password"]').fill('wrongpassword');

    // Submit login
    await page.getByRole('button', { name: 'Login' }).click();

    // Check for error message
    await expect(page.getByText('Invalid credentials')).toBeVisible();
  });
});

test.describe('Task Management', () => {
  test.beforeEach(async ({ page }) => {
    // First, sign up and log in
    await page.goto('/signup');
    await page.locator('input[name="email"]').fill('tasktest@example.com');
    await page.locator('input[name="name"]').fill('Task Test');
    await page.locator('input[name="password"]').fill('password123');
    await page.locator('input[name="confirmPassword"]').fill('password123');
    await page.getByRole('button', { name: 'Sign Up' }).click();

    // Wait for navigation to dashboard
    await page.waitForURL(/\/dashboard/);
  });

  test('should allow user to create, update, and delete tasks', async ({ page }) => {
    // Create a new task
    await page.locator('input[placeholder="Add a new task..."]').fill('Test task');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Verify task appears in list
    await expect(page.getByText('Test task')).toBeVisible();

    // Add description to the task
    await page.getByRole('button', { name: 'Add Description' }).click();
    await page.locator('textarea[placeholder="Add description..."]').fill('Test description');
    await page.getByRole('button', { name: 'Save' }).click();

    // Verify description is saved
    await expect(page.getByText('Test description')).toBeVisible();

    // Update task title
    await page.locator('input[value="Test task"]').fill('Updated task');
    await page.keyboard.press('Enter');

    // Verify task title is updated
    await expect(page.getByText('Updated task')).toBeVisible();

    // Mark task as complete
    await page.getByLabel('Toggle completion').click();

    // Verify task is marked as complete
    await expect(page.locator('.completed')).toBeVisible();

    // Delete the task
    await page.getByRole('button', { name: 'Delete' }).click();

    // Verify task is removed
    await expect(page.getByText('Updated task')).not.toBeVisible();
  });

  test('should allow filtering and sorting of tasks', async ({ page }) => {
    // Create multiple tasks
    const tasks = ['Pending Task 1', 'Completed Task', 'Pending Task 2'];

    for (const task of tasks) {
      await page.locator('input[placeholder="Add a new task..."]').fill(task);
      await page.getByRole('button', { name: 'Add Task' }).click();
    }

    // Mark one task as complete
    await page.getByLabel('Toggle completion').nth(1).click();

    // Test filtering by status
    await page.getByRole('button', { name: 'Filter' }).click();
    await page.getByText('Completed').click();

    // Verify only completed tasks are shown
    await expect(page.getByText('Completed Task')).toBeVisible();
    await expect(page.getByText('Pending Task 1')).not.toBeVisible();
    await expect(page.getByText('Pending Task 2')).not.toBeVisible();

    // Test showing all tasks
    await page.getByRole('button', { name: 'Filter' }).click();
    await page.getByText('All').click();

    // Verify all tasks are shown
    await expect(page.getByText('Completed Task')).toBeVisible();
    await expect(page.getByText('Pending Task 1')).toBeVisible();
    await expect(page.getByText('Pending Task 2')).toBeVisible();

    // Test sorting by title
    await page.getByRole('button', { name: 'Sort' }).click();
    await page.getByText('Title').click();

    // Verify tasks are sorted alphabetically
    const taskElements = page.locator('[data-testid="task-item"]');
    const taskCount = await taskElements.count();

    let prevTitle = '';
    for (let i = 0; i < taskCount; i++) {
      const currentTitle = await taskElements.nth(i).locator('input').inputValue();
      expect(currentTitle.toLowerCase()).toBeGreaterThanOrEqual(prevTitle.toLowerCase());
      prevTitle = currentTitle.toLowerCase();
    }
  });

  test('should enforce user isolation - user cannot see other users\' tasks', async ({ page }) => {
    // Create first user's tasks
    await page.locator('input[placeholder="Add a new task..."]').fill('User 1 Task');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Log out first user
    await page.getByRole('button', { name: 'Logout' }).click();

    // Sign up second user
    await page.locator('input[name="email"]').fill('user2@example.com');
    await page.locator('input[name="name"]').fill('User 2');
    await page.locator('input[name="password"]').fill('password123');
    await page.locator('input[name="confirmPassword"]').fill('password123');
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL(/\/dashboard/);

    // Verify second user doesn't see first user's tasks
    await expect(page.getByText('User 1 Task')).not.toBeVisible();

    // Create second user's tasks
    await page.locator('input[placeholder="Add a new task..."]').fill('User 2 Task');
    await page.getByRole('button', { name: 'Add Task' }).click();

    // Verify second user sees their own tasks
    await expect(page.getByText('User 2 Task')).toBeVisible();

    // Log out second user and log back in as first user
    await page.getByRole('button', { name: 'Logout' }).click();

    await page.locator('input[name="email"]').fill('tasktest@example.com');
    await page.locator('input[name="password"]').fill('password123');
    await page.getByRole('button', { name: 'Login' }).click();

    await page.waitForURL(/\/dashboard/);

    // Verify first user doesn't see second user's tasks
    await expect(page.getByText('User 2 Task')).not.toBeVisible();
    await expect(page.getByText('User 1 Task')).toBeVisible();
  });
});

test.describe('Security Features', () => {
  test('should prevent access to dashboard when not authenticated', async ({ page }) => {
    // Try to access dashboard directly without logging in
    await page.goto('/dashboard');

    // Should be redirected to login page
    await expect(page).toHaveURL(/\/login/);
    await expect(page.getByText('Please log in to continue')).toBeVisible();
  });

  test('should handle expired tokens gracefully', async ({ page }) => {
    // This test would simulate an expired token scenario
    // For now, we'll test that the app handles auth errors appropriately

    // Mock an expired token scenario by clearing localStorage after login
    await page.goto('/signup');
    await page.locator('input[name="email"]').fill('expired@example.com');
    await page.locator('input[name="name"]').fill('Expired User');
    await page.locator('input[name="password"]').fill('password123');
    await page.locator('input[name="confirmPassword"]').fill('password123');
    await page.getByRole('button', { name: 'Sign Up' }).click();

    await page.waitForURL(/\/dashboard/);

    // Simulate token expiration by clearing it
    await page.evaluate(() => localStorage.removeItem('token'));

    // Refresh page to trigger auth check
    await page.reload();

    // Should redirect to login page
    await expect(page).toHaveURL(/\/login/);
  });
});