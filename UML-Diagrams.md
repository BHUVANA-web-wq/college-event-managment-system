# UML Diagrams

## 1. Use Case Diagram

Actors:
- Admin
- Student

Admin Use Cases:
- Login
- Create Event
- Update Event
- Delete Event
- View Registrations
- Manage Participants

Student Use Cases:
- Register
- Login
- View Events
- Register for Event
- View Registration Status

## 2. Activity Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Application]
    B --> C{Select User Type}
    C -->|Admin| D[Admin Login]
    C -->|Student| E[Student Login]
    D --> F[Manage Events]
    E --> G[View Events]
    G --> H[Select Event]
    H --> I[Register for Event]
    I --> J[Save Registration]
    F --> K[Update Event Details]
    J --> L([End])
    K --> L
```

## 3. Class Diagram

```mermaid
classDiagram
    class Admin {
        +int adminId
        +String username
        +login()
        +createEvent()
        +updateEvent()
        +deleteEvent()
    }

    class Student {
        +int studentId
        +String name
        +String email
        +login()
        +viewEvents()
        +registerEvent()
    }

    class Event {
        +int eventId
        +String eventName
        +String date
        +String venue
        +create()
        +update()
    }

    class Registration {
        +int registrationId
        +int studentId
        +int eventId
        +String status
        +register()
    }

    Admin --> Event : manages
    Student --> Registration : creates
    Event --> Registration : receives
```

## 4. Conclusion

The UML diagrams represent the interactions between users and the system and explain the structure of the application.
