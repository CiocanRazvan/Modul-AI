# Pages Layout by User Role

## Public (Unauthenticated)

### Landing Page `/`
- Hero, How It Works, Benefits by Role, Core Features, FAQ, Footer
- Actions: go to Login, go to Register

### Login `/login`
- Email + password form
- Links: Register, Forgot Password
- On success: redirect to role-specific dashboard

### Register `/register`
- Creates a new organization + admin account simultaneously
- Fields: admin name/email/password, organization name/country/city/type
- On success: redirect to Admin Dashboard

### Forgot Password `/forgot-password`
- Email input to request reset link

### Reset Password `/reset-password`
- New password form (via email link)

### Set Password `/set-password`
- First-time password setup for newly created accounts

---

## STUDENT — main entry: `/dashboard/student`

### Main Page — Courses `/dashboard/student`
Redirected here after login. Two tabs at the top:
- **My Courses** — courses the student has enrolled in
- **Discover** — public courses available to enroll in

Controls:
- Search input field (placeholder: "Search courses...")
- Category dropdown (default: "All categories")
- Course grid showing cards with title, category, description, progress bar
- Each card has "Enroll" button (Discover tab) or "View →" link (My Courses tab)
- Pagination controls at bottom: "Previous" / "Next" buttons, page size selector (10, 20, 50 per page)
- For completed courses: "Download certificate" button (requires 100% progress and public visibility)
- Certificate states: "Checking certificate...", "Certificate unavailable for private courses", "Complete this course to unlock your certificate", "Download certificate"

### Course Study Page `/dashboard/student/courses/[courseId]`
- Course metadata + progress summary
- Content tree panel (sections + resources)
- Content viewer (text, PDF, video, link)
- Stable tests accessible from content tree
- "Add to test" selection for personalized test generation
- Navigate to: Test Generation, Test Runner, Progress

### Course Stats `/dashboard/student/courses/[courseId]/stats`
- Detailed progress for this course
- Content completion %, stable tests completed, average score, AI tests taken
- Attempt history list → open past attempt

### Course Tests `/dashboard/student/courses/[courseId]/tests`
- List of stable tests in this course

### Lesson `/dashboard/student/courses/[courseId]/lessons/[lessonId]`
- Individual lesson/resource viewer

### Tests List `/dashboard/student/tests`
- All tests available to the student

### Test Runner `/dashboard/student/tests/[testId]/take`
- One question at a time
- Answer selection + navigation between questions
- Optional timer
- Submit at the end

### Test Results `/dashboard/student/tests/[testId]/results`
- Score summary
- Per-question review: student answer vs correct answer
- Report question button (AI-generated tests only)

### Test History `/dashboard/student/tests/[testId]/history`
- Past attempts for this test

### Adaptive Test `/dashboard/student/adaptive`
- AI-adaptive exercise session

### Adaptive Test Runner `/dashboard/student/adaptive/test`
- Adaptive question flow

### Adaptive Results `/dashboard/student/adaptive/results`
- Results of adaptive session

### My Progress `/dashboard/student/progress`
- Summary stats: active courses, completed courses, total tests taken
- List of courses with progress → navigate to Course Stats

### Profile `/dashboard/student/profile`
- User avatar (initial letter in gradient circle)
- Display name, email, role badge, account status
- "Refresh" button (top right, reloads profile from server)
- **Personal Information** section:
  - First Name, Last Name, Email input fields
  - "Save Changes" button
  - Success/error message below button
- **Change Password** section:
  - Current Password input
  - New Password, Confirm New Password inputs
  - "Update Password" button
  - Validation: password must be ≥8 characters and both new password fields must match
- **Organization** section (read-only):
  - Organization name, type, country, city, address, phone number

### Rewards `/dashboard/student/rewards`
- Student rewards dashboard
- Display accumulated points, badges, and achievements
- Reward redemption options

---

## TEACHER — main entry: `/dashboard/teacher`

### Main Page — My Courses `/dashboard/teacher`
Redirected here after login.
- Page heading "My courses" with total course count
- "Create course" button (top right, contains Material Symbols "add" icon)
- Status filter tabs (desktop) or dropdown (mobile): "All", "Published", "Draft", "Hidden"
- Search input (placeholder: "Search courses...")
- Course list as table with rows:
  - Course title (left, with category label below)
  - Status badge (Published/Draft/Hidden)
  - "Edit" button (desktop; navigates to `/dashboard/teacher/courses/[courseId]/edit`)
  - "Manage" button (desktop; navigates to `/dashboard/teacher/courses/[courseId]`)
  - Dropdown menu (mobile; same Edit/Manage options)
- Empty state message: "No courses found."
- Error state with "Retry" button if load fails

### Course Management `/dashboard/teacher/courses/[courseId]`
Two tabs:
- **Content** — course metadata, content tree, stable tests
- **Students** — students enrolled (grouped by class), assignment controls
- Navigate to: Course Editor, Test Editor

### Course Editor `/dashboard/teacher/courses/[courseId]/edit`
- Edit course title, description, visibility
- Build/edit content tree: add/reorder/delete sections and resources (text, PDF, video, link)
- Add test nodes to the content tree

### New Course `/dashboard/teacher/courses/new`
- Create course form (title, description, visibility)

### Test Builder — Lesson Level `/dashboard/teacher/courses/[courseId]/lessons/[lessonId]/test-builder`
Primary interface for editing stable tests within a lesson:
- Lesson name (read-only)
- Test title input field
- Description input field (optional)
- Time limit control with - / + buttons and numeric input (in seconds)
- "Save settings" button (below time limit)
- AI question count selector with - / + buttons and numeric input (1–50 questions)
- "Generate AI" button (blue/indigo button with bot icon)
- Warning messages if time limit is too low or title is missing
- Question navigator sidebar (desktop only): grid of numbered question buttons for quick jump
- Per-question card showing:
  - Question number in left badge
  - Question type selector: Single choice, Multiple choice, True/False
  - Textarea for question prompt
  - Answer options (checkboxes for multiple choice, radio for single/true-false)
  - "Add option" button (for non-True/False questions)
  - "Save" and "Delete" buttons for each question

### Test Builder — Legacy Helper `/dashboard/teacher/courses/[courseId]/test-builder`
Legacy route that redirects to the lesson-level test builder when a specific lessonId exists.

### Course Analytics `/dashboard/teacher/courses/[courseId]/analytics`
- Student performance analytics for this course

### Course Students `/dashboard/teacher/courses/[courseId]/students`
- Students enrolled in this course grouped by class
- Assignment controls (assign/unassign classes)

### Alerts Dashboard `/dashboard/teacher/tests`
Teacher notification and alert center (not a tests list)
- Displays alerts about student activity, assignment status, test submissions
- Navigation link in sidebar labeled "Alerts"

### Students Overview `/dashboard/teacher/students`
- Students in courses taught by this teacher

### Profile `/dashboard/teacher/profile`
- User avatar (initial letter in gradient circle)
- Display name, email, role badge, account status
- "Refresh" button (top right, reloads profile from server)
- **Personal Information** section:
  - First Name, Last Name, Email input fields
  - "Save Changes" button
  - Success/error message below button
- **Change Password** section:
  - Current Password input
  - New Password, Confirm New Password inputs
  - "Update Password" button
  - Validation: password must be ≥8 characters and both new password fields must match
- **Organization** section (read-only):
  - Organization name, type, country, city, address, phone number

---

## ORG_ADMIN — main entry: `/dashboard/admin`

### Main Page — Admin Dashboard `/dashboard/admin`
Redirected here after login. Dashboard displays:
- **Quick Links** section (three cards):
  - "Manage Users" (navigate to `/dashboard/admin/users`)
  - "Manage Classes" (navigate to `/dashboard/admin/classes`)
  - "Settings" (navigate to `/dashboard/admin/settings`)
- **Organization Summary** card showing:
  - Organization name, type, country, city, address, phone number
  - "Edit" button to toggle inline editing mode
  - "Save Changes" button (when in edit mode)
- KPIs: total students, teachers, classes, courses (specific labels in metric cards)
- Subscription info and plan status

### User Management `/dashboard/admin/users`
- Table of all users (students + teachers), filterable by role and status
- Search by name or email
- Column headers: user name, email, role badge, status badge
- Per-user actions: "Edit" and "Delete" buttons (or dropdown menu on mobile)
- "Create User" button (top right)
- Bulk import via CSV option
- Edit user details in modal: name, email, role, status
- Activate / deactivate toggle
- Set teacher assignment scope: ALL_CLASSES or SELECTED_CLASSES
- If SELECTED_CLASSES: checkbox list of allowed classes for that teacher

### Classes Page `/dashboard/admin/classes`
- List of all classes in the organization
- Create new class (name, academic year, description, optional teachers)
- Navigate to Class Management for each class

### Class Management `/dashboard/admin/classes/[classId]`
- Edit class details (name, academic year, description)
- View student list
- Add available students to class
- Remove students from class

### Courses Overview `/dashboard/admin/courses`
- View all courses in the organization

### Settings `/dashboard/admin/settings`
- Organization-level settings

### Profile `/dashboard/admin/profile`
- User avatar (initial letter in gradient circle)
- Display name, email, role badge, account status
- "Refresh" button (top right, reloads profile from server)
- **Personal Information** section:
  - First Name, Last Name, Email input fields
  - "Save Changes" button
  - Success/error message below button
- **Change Password** section:
  - Current Password input
  - New Password, Confirm New Password inputs
  - "Update Password" button
  - Validation: password must be ≥8 characters and both new password fields must match
- **Organization** section (read-only):
  - Organization name, type, country, city, address, phone number

### Rewards `/dashboard/admin/rewards`
- Organization rewards dashboard
- Manage student rewards, badges, achievements
- View reward distribution and usage analytics

---

## PLATFORM_ADMIN

Same layout as ORG_ADMIN but with cross-organization access.
- Can create users with any role including ORG_ADMIN and PLATFORM_ADMIN
- Dashboard shows platform-wide counts across all organizations

---

## Shared Layout — Dashboard `/dashboard/layout`

All authenticated users share a common dashboard shell:
- **Sidebar** with role-specific navigation links
- **Navbar** with profile menu, theme toggle
- **Customer Support Chat** widget (AI-powered, available to all roles)
- Role-based redirect on login:
  - STUDENT → `/dashboard/student`
  - TEACHER → `/dashboard/teacher`
  - ORG_ADMIN / PLATFORM_ADMIN → `/dashboard/admin`
