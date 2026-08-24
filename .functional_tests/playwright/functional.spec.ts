import { test, expect } from '@playwright/test';

const baseUrl = process.env.BASE_URL || 'http://127.0.0.1:54690';

test.describe('UI Pages Rendering and Content', () => {
  const pages = [
    { path: '/welcome.xhtml', title: 'JSF 2.2 Compatibility Test', heading: 'JSF 2.2 Compatibility Test' },
    { path: '/home.xhtml', title: 'Home', heading: 'Dashboard' },
    { path: '/contact.xhtml', title: 'Contact Us', heading: 'Contact Us' },
    { path: '/products.xhtml', title: 'Products', heading: 'Product Listing' },
    { path: '/profile.xhtml', title: 'Profile', heading: 'User Profile' },
  ];

  for (const { path, title, heading } of pages) {
    test(`Verify ${path} renders with correct title and heading`, async ({ page }) => {
      const response = await page.goto(`${baseUrl}${path}`);
      expect(response?.status()).toBeLessThan(400);
      await expect(page).toHaveTitle(title);
      await expect(page.locator('h1')).toHaveText(heading);
    });

    test(`Page ${path} renders without errors`, async ({ page }) => {
      const response = await page.goto(`${baseUrl}${path}`);
      expect(response?.status()).toBeLessThan(400);
      // Simple sanity check: ensure the body is not empty
      await expect(page.locator('body')).not.toBeEmpty();
    });
  }
});

test.describe('Navigation Links', () => {
  const links = ['Welcome', 'Home', 'Profile', 'Products', 'Contact'];

  test('All navigation links are present on Welcome page and work', async ({ page }) => {
    await page.goto(`${baseUrl}/welcome.xhtml`);
    for (const linkText of links) {
      const link = page.getByRole('link', { name: linkText });
      await expect(link).toBeVisible();
      const [newPage] = await Promise.all([
        page.waitForNavigation(),
        link.click(),
      ]);
      await expect(page).toHaveURL(new RegExp(`${linkText.toLowerCase()}.xhtml$`));
      // Navigate back to welcome for next iteration
      await page.goto(`${baseUrl}/welcome.xhtml`);
    }
  });
});

test.describe('Contact Form Interaction', () => {
  test('Submit contact form displays status message', async ({ page }) => {
    await page.goto(`${baseUrl}/contact.xhtml`);
    await page.fill('#name', 'John Doe');
    await page.fill('#email', 'john@example.com');
    await page.fill('#subject', 'Testing');
    await page.fill('#message', 'This is a test message.');
    await Promise.all([
      page.waitForResponse(resp => resp.url().includes('/contact.xhtml') && resp.status() < 400),
      page.click('#submitContact'),
    ]);
    const status = page.locator('p >> xpath=./h:outputText');
    await expect(status).toBeVisible();
  });
});

test.describe('Profile Form Interaction', () => {
  test('Save profile form does not navigate away', async ({ page }) => {
    await page.goto(`${baseUrl}/profile.xhtml`);
    await page.fill('#name', 'Alice');
    await page.fill('#email', 'alice@example.com');
    await page.fill('#role', 'Admin');
    await page.fill('#department', 'IT');
    await Promise.all([
      page.waitForResponse(resp => resp.url().includes('/profile.xhtml') && resp.status() < 400),
      page.click('#saveProfile'),
    ]);
    await expect(page).toHaveURL(`${baseUrl}/profile.xhtml`);
  });
});

test.describe('Welcome Page Hello Form', () => {
  test('Say Hello updates message output', async ({ page }) => {
    await page.goto(`${baseUrl}/welcome.xhtml`);