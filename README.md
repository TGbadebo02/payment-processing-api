# Payment Processing API

A backend REST API for managing user accounts, transferring simulated funds,
and retrieving transaction history. The project is a small-scale simulation of
the core backend functionality used by digital wallets and payment platforms.

> **Portfolio project:** This application uses fictional funds. It does not
> process real money or connect to banks or payment providers.

## Problem Statement

Digital wallets, marketplaces, and other financial applications need a reliable
way to manage accounts, move funds, and maintain a traceable history of every
balance change. Building these features requires more than basic CRUD operations:
the system must authenticate users, enforce account ownership, prevent invalid
transfers, and keep balances consistent when multiple requests occur.

This project demonstrates how those problems can be addressed with a secure,
transactional Spring Boot API.

## Project Status

**Planning and design.** The initial domain model, user stories, business rules,
and development roadmap have been defined. Implementation is the next phase.

## MVP User Stories

- As a new user, I can register for an account.
- As a registered user, I can log in securely.
- As a user, I can create a bank account for simulated funds.
- As a user, I can view my accounts and balances.
- As a user, I can transfer funds from my account to another account.
- As a user, I can view my transaction history.

## Planned Features

- [ ] User registration
- [ ] Login with JWT authentication
- [ ] Bank account creation
- [ ] Account balance retrieval
- [ ] Simulated account funding
- [ ] Account-to-account transfers
- [ ] Transaction history
- [ ] Request validation and consistent API errors
- [ ] OpenAPI/Swagger documentation
- [ ] Unit and integration tests
- [ ] Docker-based local setup

## Business Rules

- Every email address must be unique.
- Passwords must be hashed and must never be stored as plain text.
- Each bank account must belong to exactly one user.
- Only an account owner may transfer funds from that account.
- A transfer amount must be greater than zero.
- The source and destination accounts must be different.
- Both accounts must be active.
- Both accounts must use the same currency for the MVP.
- The source account must have sufficient funds.
- A transfer must update both balances together or update neither balance.
- A successful transfer must create one debit entry and one credit entry.
- Transaction history entries must be immutable.

## Domain Model

```mermaid
classDiagram
    direction LR

    class User {
        -UUID id
        -String fullName
        -String email
        -String passwordHash
        -Instant createdAt
    }

    class BankAccount {
        -UUID id
        -String accountNumber
        -BigDecimal balance
        -String currency
        -AccountStatus status
        -Instant createdAt
    }

    class Transfer {
        -UUID id
        -BigDecimal amount
        -String reference
        -TransferStatus status
        -Instant createdAt
        -Instant completedAt
    }

    class Transaction {
        -UUID id
        -TransactionType type
        -BigDecimal amount
        -BigDecimal balanceAfter
        -Instant createdAt
    }

    class AccountStatus {
        <<enumeration>>
        ACTIVE
        FROZEN
        CLOSED
    }

    class TransferStatus {
        <<enumeration>>
        PENDING
        COMPLETED
        FAILED
    }

    class TransactionType {
        <<enumeration>>
        DEBIT
        CREDIT
    }

    User "1" --> "0..*" BankAccount : owns
    BankAccount "1" --> "0..*" Transfer : sends
    BankAccount "1" --> "0..*" Transfer : receives
    Transfer "1" --> "0..2" Transaction : creates
    BankAccount "1" --> "0..*" Transaction : records

    BankAccount --> AccountStatus : has
    Transfer --> TransferStatus : has
    Transaction --> TransactionType : has
```

### Relationship Summary

- One `User` can own zero or many `BankAccount` records.
- Every `BankAccount` belongs to exactly one `User`.
- Every `Transfer` has one source account and one destination account.
- A successful `Transfer` produces two `Transaction` entries: a debit for the
  sender and a credit for the receiver.
- One `BankAccount` can contain many immutable transaction entries.

## Planned API Endpoints

| Method | Endpoint | Description | Authentication |
| --- | --- | --- | --- |
| `POST` | `/api/auth/register` | Register a new user | No |
| `POST` | `/api/auth/login` | Log in and receive a JWT | No |
| `POST` | `/api/accounts` | Create a bank account | Yes |
| `GET` | `/api/accounts` | List the current user's accounts | Yes |
| `GET` | `/api/accounts/{id}` | Retrieve an owned account | Yes |
| `POST` | `/api/accounts/{id}/fund` | Add simulated funds | Yes |
| `POST` | `/api/transfers` | Transfer funds between accounts | Yes |
| `GET` | `/api/transfers/{id}` | Retrieve an accessible transfer | Yes |
| `GET` | `/api/accounts/{id}/transactions` | View an account's history | Yes |

These endpoints are part of the proposed MVP and may change as the application
is implemented.

## Technology Stack

- Java 21
- Spring Boot
- Spring Web
- Spring Security
- Spring Data JPA / Hibernate
- PostgreSQL
- Flyway database migrations
- JSON Web Tokens (JWT)
- Maven
- Docker and Docker Compose
- JUnit 5
- Testcontainers
- OpenAPI / Swagger UI

## Planned Architecture

The application will use a layered structure:

```text
HTTP request
    -> Controller: validates and translates HTTP input
    -> Service: applies business rules and coordinates transfers
    -> Repository: reads and writes persistent data
    -> PostgreSQL database
```

DTOs will be used at the API boundary so that persistence entities and sensitive
fields, such as password hashes, are not exposed in responses.

## Key Technical Decisions

- **`BigDecimal` for money:** avoids the rounding errors associated with
  floating-point values such as `double`.
- **Database transactions:** ensure that both sides of a transfer succeed or
  both are rolled back.
- **Account-level locking:** will help prevent concurrent requests from spending
  the same balance twice.
- **Immutable transaction records:** provide an auditable history of balance
  changes.
- **JWT authentication:** allows the stateless API to identify and authorize
  users.
- **Flyway migrations:** provide repeatable, version-controlled database schema
  changes.

## Development Roadmap

1. Define the MVP, business rules, and domain model.
2. Generate the Spring Boot application and review its dependencies.
3. Configure PostgreSQL and create the first Flyway migration.
4. Implement and test user registration.
5. Implement login and JWT authentication.
6. Implement bank account management and simulated funding.
7. Implement concurrency-safe transfers.
8. Implement transaction history.
9. Add integration tests and OpenAPI documentation.
10. Add Docker setup and complete the usage documentation.

## Running the Project

Setup instructions will be added after the Spring Boot application and Docker
configuration have been created.

## Testing

Testing instructions will be added with the first implemented feature. The
planned test strategy includes unit tests for business rules and integration
tests against PostgreSQL using Testcontainers.

## Known Limitations

- All funds are simulated.
- The API does not connect to banks or payment providers.
- The MVP will support transfers only between accounts using the same currency.
- Regulatory requirements such as KYC, AML, PCI DSS, and financial licensing
  are outside the scope of this portfolio project.

## Learning Goals

This project is being developed to practise and demonstrate:

- REST API design with Spring Boot
- Authentication and authorization with Spring Security
- Relational data modelling with JPA and PostgreSQL
- Transaction management and concurrency control
- Validation and API error handling
- Unit and integration testing
- Docker-based local development
- Technical documentation and architectural decision-making

## License

This project is intended for educational and portfolio use.
