import {expect,test} from "@playwright/test";

test("filters roster and queues a validated demo invite",async({page})=>{
  await page.goto("/");
  await expect(page.getByRole("heading",{name:/Know who signed/})).toBeVisible();
  await page.getByRole("button",{name:"Pending"}).click();
  await expect(page.getByText("Nina Patel")).toBeVisible();
  await expect(page.getByText("Amara Lewis")).toBeHidden();
  await page.getByRole("button",{name:/Add signer/}).click();
  await page.getByRole("button",{name:"Add pending signer"}).click();
  await expect(page.locator(".error")).toContainText("full name");
  await page.getByLabel("Full name").fill("Jamie Rivera");
  await page.getByLabel("Email").fill("jamie@example.com");
  await page.getByRole("button",{name:"Add pending signer"}).click();
  await expect(page.getByRole("status")).toContainText("no email was sent");
  await expect(page.getByText("Jamie Rivera")).toBeVisible();
});

test("exports the roster and has no mobile overflow",async({page})=>{
  await page.goto("/");
  const download=page.waitForEvent("download");
  await page.getByRole("button",{name:"Export roster"}).click();
  expect((await download).suggestedFilename()).toBe("riverlight-release-roster.csv");
  const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);
  expect(overflow).toBeLessThanOrEqual(1);
});
