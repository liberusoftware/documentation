# Real Estate Instructions — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `real-estate-instructions`
**Host repository:** [`project-real-estate-laravel-go`](https://github.com/liberusoftware/project-real-estate-laravel-go)
**Capability module package:** `module-real-estate-instructions-laravel-go` (`github.com/liberusoftware/module-real-estate-instructions-laravel-go`)
**Host source status:** README-only provisioned shell; no product source tree was present in the inspected default-branch root.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Agency agreements**
- **Ownership checks**
- **Terms**
- **Disclosures**
- **Approvals**
- **Withdrawal**

### Adapter boundary

net/http/Chi/pgx backend; publish the approved OpenAPI /api/v1 contract and reuse only supported presentation boundaries.

Do not infer routes, DTO fields, database tables, screens or state transitions from the capability label. Derive transport fields from the versioned API schema and map only to observed domain actions, queries, policies and invariants. Where the source mapping has no evidence, record a proposed design separately and label it as proposed.

### Required implementation and verification evidence

- Pin the host and capability-module repository commit SHAs and list concrete source entry points.
- Record request/response DTOs, validation, authorization, tenant context, idempotency, concurrency and error mappings.
- Link capability-specific handlers/screens, repositories/services and tests; a manifest, registration constant or generated README is not implementation evidence.
- Demonstrate contract, authorization, tenant-isolation, failure/retry, migration and end-to-end tests, with successful build/test logs.
- Document configuration, secrets, observability, deployment, rollback and supported platform/runtime versions.

### Observed domain and transport source evidence

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [InstructionPolicy.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-instructions/src/Policies/InstructionPolicy.php) | `public function viewAny(AuthUser $authUser): bool`<br>`public function view(AuthUser $authUser, Instruction $instruction): bool`<br>`public function create(AuthUser $authUser): bool`<br>`public function update(AuthUser $authUser, Instruction $instruction): bool`<br>`public function delete(AuthUser $authUser, Instruction $instruction): bool`<br>`public function deleteAny(AuthUser $authUser): bool`<br>`public function restore(AuthUser $authUser, Instruction $instruction): bool`<br>`public function forceDelete(AuthUser $authUser, Instruction $instruction): bool`<br>`public function forceDeleteAny(AuthUser $authUser): bool`<br>`public function restoreAny(AuthUser $authUser): bool`<br>`public function replicate(AuthUser $authUser, Instruction $instruction): bool`<br>`public function reorder(AuthUser $authUser): bool` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [Instruction.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-instructions/src/Models/Instruction.php) | No literal fillable array detected; inspect the model and API schema. |

| Observed API controller | Handler signatures |
| --- | --- |
| [InstructionController.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-instructions-api/src/Http/Controllers/InstructionController.php) | `public function index(Request $request): JsonResponse`<br>`public function store(Request $request, CreateInstruction $create): JsonResponse`<br>`public function show(Request $request, Instruction $instruction): JsonResponse`<br>`public function update(Request $request, Instruction $instruction, UpdateInstruction $update): JsonResponse`<br>`public function destroy(Request $request, Instruction $instruction, DeleteInstruction $delete): Response`<br>`public function transition(Request $request, Instruction $instruction, string $status, TransitionInstruction $transition): JsonResponse` |

**Observed route declarations:**

[modules/real-estate-instructions-api/routes/api.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-instructions-api/routes/api.php)

```php
Route::prefix('api/v1/real-estate/instructions')->middleware(['api', 'auth:sanctum', 'throttle:api', 'api.idempotency'])->group(function (): void {
Route::get('/', [InstructionController::class, 'index'])->name('real-estate.instructions.index');
Route::post('/', [InstructionController::class, 'store'])->name('real-estate.instructions.store');
Route::post('/{instruction}/transition/{status}', [InstructionController::class, 'transition'])->name('real-estate.instructions.transition');
Route::get('/{instruction}', [InstructionController::class, 'show'])->name('real-estate.instructions.show');
Route::delete('/{instruction}', [InstructionController::class, 'destroy'])->name('real-estate.instructions.destroy');
```
<!-- layer-implementation-plan:end -->
