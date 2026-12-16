# Testing technology reference

Liberu uses layered tests: fast domain tests, Laravel feature/integration tests, adapter contract tests, browser/accessibility checks, architecture tests, and deployment verification.

## Example

```php
it('conceals a record belonging to another team', function (): void {
    $record = Record::factory()->for($otherTeam)->create();

    actingAs($userInCurrentTeam)
        ->getJson("/api/v1/records/{$record->id}")
        ->assertNotFound(); // 404 prevents cross-tenant resource enumeration per TENANCY.md
});
```

Test authorization, tenant isolation, validation, idempotency, concurrency, migrations, queued work, failure recovery, and user-visible loading/empty/error states. Keep tests close to the owning module and run the full compatibility matrix in CI.

Official references: [Laravel testing](https://laravel.com/docs/13.x/testing), [Pest installation](https://pestphp.com/docs/installation), [Pest expectations](https://pestphp.com/docs/expectations), [Playwright](https://playwright.dev/docs/intro), and [axe-core](https://github.com/dequelabs/axe-core). Related local guides: [testing standard](../standards/TESTING.md), [CI](../standards/CI.md), and [Pest](https://pestphp.com/).
