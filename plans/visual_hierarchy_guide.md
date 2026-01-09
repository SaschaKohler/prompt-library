# PromptHUB Visual Hierarchy Guide

## Overview
This guide provides specific visual hierarchy recommendations for PromptHUB, ensuring consistent information architecture and user flow across all pages.

---

## Typography Hierarchy

### Scale & Usage

```
Level 1 (Heading 1) - Page Titles
├─ Size: 3rem (48px) desktop, 2.25rem (36px) mobile
├─ Weight: 800 (extrabold)
├─ Line Height: 1.25
├─ Usage: Main page titles (e.g., "Welcome to PromptHUB")
└─ Spacing: 1.5rem (24px) bottom margin

Level 2 (Heading 2) - Section Titles
├─ Size: 1.875rem (30px) desktop, 1.5rem (24px) mobile
├─ Weight: 700 (bold)
├─ Line Height: 1.25
├─ Usage: Major sections (e.g., "Featured Prompts")
└─ Spacing: 1rem (16px) bottom margin

Level 3 (Heading 3) - Subsection Titles
├─ Size: 1.5rem (24px) desktop, 1.25rem (20px) mobile
├─ Weight: 600 (semibold)
├─ Line Height: 1.25
├─ Usage: Card titles, form sections
└─ Spacing: 0.75rem (12px) bottom margin

Level 4 (Heading 4) - Component Titles
├─ Size: 1.25rem (20px)
├─ Weight: 600 (semibold)
├─ Line Height: 1.25
├─ Usage: Small card titles, list items
└─ Spacing: 0.5rem (8px) bottom margin

Body Large
├─ Size: 1.125rem (18px)
├─ Weight: 400 (normal)
├─ Line Height: 1.625
├─ Usage: Introductory text, important descriptions
└─ Spacing: 1rem (16px) bottom margin

Body Base
├─ Size: 1rem (16px)
├─ Weight: 400 (normal)
├─ Line Height: 1.5
├─ Usage: Standard body text, descriptions
└─ Spacing: 0.75rem (12px) bottom margin

Body Small
├─ Size: 0.875rem (14px)
├─ Weight: 400 (normal)
├─ Line Height: 1.5
├─ Usage: Metadata, secondary information
└─ Spacing: 0.5rem (8px) bottom margin

Caption
├─ Size: 0.75rem (12px)
├─ Weight: 400 (normal)
├─ Line Height: 1.25
├─ Usage: Timestamps, helper text, badges
└─ Spacing: 0.25rem (4px) bottom margin
```

---

## Page-Specific Hierarchy

### Home Page ([`home.html`](prompt_library/templates/home.html))

```
Visual Flow:
1. Hero Section (Primary Focus)
   ├─ Heading 1: "Welcome to PromptHUB"
   ├─ Body Large: Tagline
   └─ CTA Button: "Browse Prompts" (Primary)

2. Featured Prompts (Secondary Focus)
   ├─ Heading 2: "Featured Prompts"
   └─ Grid of Cards
       ├─ Heading 4: Prompt title
       ├─ Body Small: Description (truncated)
       ├─ Caption: Author & rating
       └─ Badges: Categories

3. Get Started Section (Tertiary Focus)
   ├─ Heading 2: "Get Started"
   └─ Three-column layout
       ├─ Icon (visual anchor)
       ├─ Heading 4: Feature name
       └─ Body Small: Description
```

**Visual Weight Distribution:**
- Hero: 40% of attention
- Featured Prompts: 45% of attention
- Get Started: 15% of attention

---

### Prompt List Page ([`prompt_list.html`](prompts/templates/prompts/prompt_list.html))

```
Visual Flow:
1. Page Header
   ├─ Heading 2: "Prompts"
   └─ Breadcrumb (if applicable)

2. Filter Bar (Sticky)
   ├─ Form Label: "Search", "Category", "Sort by"
   ├─ Form Inputs: Equal visual weight
   └─ Button: "Search" (Primary)

3. Action Bar
   └─ Button: "Create New Prompt" (Success color)

4. Prompt Grid
   └─ Cards (Equal visual weight)
       ├─ Heading 4: Title (Primary focus)
       ├─ Body Small: Description
       ├─ Metadata Row
       │   ├─ Avatar + Username
       │   └─ Date
       ├─ Rating Row
       │   ├─ Star icon + Score
       │   └─ Favorite button
       └─ Badge Row: Categories

5. Pagination
   └─ Navigation controls (Subtle)
```

**Information Hierarchy:**
1. Prompt title (most important)
2. Description
3. Rating & author
4. Categories
5. Date

---

### Prompt Detail Page ([`prompt_detail.html`](prompts/templates/prompts/prompt_detail.html))

```
Visual Flow:
1. Prompt Header Card
   ├─ Heading 2: Prompt title
   ├─ Metadata Row
   │   ├─ Body Small: Author
   │   └─ Caption: Date
   ├─ Badge Row: Categories
   ├─ Code Block: Prompt content (Primary focus)
   │   └─ Monospace font, syntax highlighting
   ├─ Body Base: Description
   └─ Action Row
       ├─ Rating display (prominent)
       └─ Favorite button

2. Rating Form Card (Authenticated users)
   ├─ Heading 3: "Rate this Prompt"
   ├─ Star selector
   └─ Button: "Rate" (Primary)

3. Comments Section Card
   ├─ Heading 3: "Comments"
   ├─ Comment Form (Authenticated)
   │   ├─ Textarea
   │   └─ Button: "Add Comment" (Primary)
   └─ Comment List
       └─ Comment Item
           ├─ Avatar
           ├─ Username + Timestamp
           └─ Comment content
```

**Reading Pattern:**
1. Title → Categories (F-pattern)
2. Prompt content (Z-pattern)
3. Rating & actions
4. Comments (linear)

---

### Profile Page ([`profile.html`](accounts/templates/accounts/profile.html))

```
Visual Flow:
1. Profile Header
   ├─ Avatar (Large, 80px)
   ├─ Heading 2: Username
   └─ Body Small: Email

2. Profile Information
   ├─ Heading 3: Section titles
   └─ Body Base: Content

3. Edit Form
   ├─ Form Labels
   ├─ Form Inputs
   └─ Button: "Update Profile" (Primary)

4. User Activity (Future)
   ├─ Tabs: "My Prompts", "Favorites", "Comments"
   └─ Content grid
```

---

## Color Hierarchy

### Semantic Color Usage

```
Primary Actions (Link Blue)
├─ Primary buttons
├─ Active navigation items
├─ Important links
└─ Focus states

Success Actions (Green)
├─ Create/Add buttons
├─ Success messages
├─ Positive indicators
└─ Confirmation states

Warning Actions (Yellow)
├─ Edit buttons
├─ Warning messages
├─ Attention indicators
└─ Caution states

Danger Actions (Red)
├─ Delete buttons
├─ Error messages
├─ Destructive actions
└─ Favorite indicators

Neutral Actions (Gray)
├─ Secondary buttons
├─ Cancel actions
├─ Disabled states
└─ Subtle elements
```

### Color Weight Distribution

**Light Mode:**
```
Background Hierarchy:
1. bg-light (#ffffff) - Main background
2. surface-light (#f6f8fa) - Cards, sidebar
3. border-light (#d0d7de) - Dividers

Text Hierarchy:
1. text-light (#24292f) - Primary text (100% opacity)
2. text-secondary-light (#57606a) - Secondary text (70% opacity)
3. text-tertiary-light - Disabled text (50% opacity)
```

**Dark Mode:**
```
Background Hierarchy:
1. bg-dark (#0d1117) - Main background
2. surface-dark (#161b22) - Cards, sidebar
3. border-dark (#30363d) - Dividers

Text Hierarchy:
1. text-dark (#f0f6fc) - Primary text (100% opacity)
2. text-secondary-dark (#8b949e) - Secondary text (70% opacity)
3. text-tertiary-dark - Disabled text (50% opacity)
```

---

## Spacing System

### Vertical Rhythm

```
Component Spacing:
├─ Section spacing: 3rem (48px) - 4rem (64px)
├─ Card spacing: 1.5rem (24px)
├─ Element spacing: 1rem (16px)
├─ Inline spacing: 0.5rem (8px)
└─ Tight spacing: 0.25rem (4px)

Responsive Adjustments:
Mobile (< 768px):
├─ Section spacing: 2rem (32px)
├─ Card spacing: 1rem (16px)
└─ Padding: 1rem (16px)

Tablet (768px - 1024px):
├─ Section spacing: 2.5rem (40px)
├─ Card spacing: 1.25rem (20px)
└─ Padding: 1.5rem (24px)

Desktop (> 1024px):
├─ Section spacing: 3rem (48px)
├─ Card spacing: 1.5rem (24px)
└─ Padding: 2rem (32px)
```

### Container Widths

```
Narrow (Reading content):
└─ max-w-2xl (672px) - Blog posts, forms

Medium (Standard content):
└─ max-w-4xl (896px) - Detail pages, profiles

Wide (Grid layouts):
└─ max-w-7xl (1280px) - List pages, dashboards

Full (Immersive):
└─ max-w-none - Special layouts
```

---

## Interactive States

### Button States

```
Default State:
├─ Background: Solid color
├─ Border: None or 1px
├─ Shadow: sm (subtle)
└─ Cursor: pointer

Hover State:
├─ Background: Darker shade (10%)
├─ Shadow: md (elevated)
├─ Transform: translateY(-1px)
└─ Transition: 200ms ease

Focus State:
├─ Outline: 2px ring
├─ Ring color: Matches button color
├─ Ring offset: 2px
└─ Visible keyboard focus

Active State:
├─ Background: Darker shade (20%)
├─ Transform: translateY(0)
└─ Shadow: sm

Disabled State:
├─ Opacity: 50%
├─ Cursor: not-allowed
└─ No hover effects
```

### Card States

```
Default State:
├─ Background: surface color
├─ Border: 1px solid border color
├─ Shadow: sm
└─ Transition: all 200ms

Hover State (Interactive cards):
├─ Border color: link color
├─ Shadow: md
├─ Transform: translateY(-2px)
└─ Cursor: pointer

Focus State (Keyboard navigation):
├─ Outline: 2px ring
└─ Ring color: link color

Active State:
├─ Background: Slightly darker
└─ Transform: translateY(0)
```

### Form Input States

```
Default State:
├─ Background: bg color
├─ Border: 1px solid border color
├─ Padding: 0.5rem 0.75rem
└─ Transition: border-color 200ms

Focus State:
├─ Border: 2px solid link color
├─ Ring: 2px link color
├─ Outline: none
└─ Background: unchanged

Error State:
├─ Border: 2px solid danger color
├─ Ring: 2px danger color
├─ Background: danger-50
└─ Error message below

Success State:
├─ Border: 2px solid success color
├─ Ring: 2px success color
└─ Success icon (optional)

Disabled State:
├─ Background: neutral-100
├─ Cursor: not-allowed
├─ Opacity: 60%
└─ No interactions
```

---

## Grid Systems

### Responsive Grid Breakpoints

```
Mobile First Approach:

Base (< 640px):
└─ grid-cols-1 (Single column)

Small (640px - 768px):
└─ grid-cols-2 (Two columns)

Medium (768px - 1024px):
└─ grid-cols-3 (Three columns)

Large (1024px+):
└─ grid-cols-4 (Four columns)

Extra Large (1280px+):
└─ grid-cols-4 or grid-cols-6 (Context dependent)
```

### Grid Gap Spacing

```
Tight Grid:
└─ gap-2 (0.5rem / 8px)

Standard Grid:
└─ gap-4 (1rem / 16px)

Spacious Grid:
└─ gap-6 (1.5rem / 24px)

Extra Spacious:
└─ gap-8 (2rem / 32px)
```

---

## Icon System

### Icon Sizes

```
Extra Small: 12px (0.75rem)
├─ Usage: Inline with small text
└─ Context: Badges, captions

Small: 16px (1rem)
├─ Usage: Inline with body text
└─ Context: Form labels, list items

Medium: 20px (1.25rem)
├─ Usage: Buttons, navigation
└─ Context: Primary actions

Large: 24px (1.5rem)
├─ Usage: Feature highlights
└─ Context: Empty states, headers

Extra Large: 32px (2rem)
├─ Usage: Hero sections
└─ Context: Landing pages, onboarding
```

### Icon Color Hierarchy

```
Primary Icons:
└─ text-text-light / text-text-dark

Secondary Icons:
└─ text-text-secondary-light / text-text-secondary-dark

Action Icons:
└─ text-link-light / text-link-dark

Status Icons:
├─ Success: text-success
├─ Warning: text-warning
└─ Danger: text-danger
```

---

## Animation Timing

### Duration Guidelines

```
Micro-interactions:
└─ 150ms - Hover effects, button presses

Standard Transitions:
└─ 200ms - Color changes, opacity

Medium Transitions:
└─ 300ms - Slide-ins, fade-ins

Long Transitions:
└─ 500ms - Page transitions, modals

Extra Long:
└─ 1000ms+ - Loading animations, celebrations
```

### Easing Functions

```
ease-in-out: Default for most transitions
├─ cubic-bezier(0.4, 0, 0.2, 1)
└─ Usage: Color, opacity, size changes

ease-out: Entering elements
├─ cubic-bezier(0, 0, 0.2, 1)
└─ Usage: Slide-ins, scale-ups

ease-in: Exiting elements
├─ cubic-bezier(0.4, 0, 1, 1)
└─ Usage: Slide-outs, scale-downs

spring: Playful interactions
├─ Custom spring physics
└─ Usage: Modals, tooltips
```

---

## Accessibility Hierarchy

### Focus Order

```
1. Skip to main content link
2. Logo / Home link
3. Primary navigation
4. Search input
5. Main content
6. Secondary actions
7. Footer links
```

### ARIA Landmarks

```
<header role="banner">
  └─ Site header with logo and navigation

<nav role="navigation" aria-label="Main">
  └─ Primary navigation menu

<main role="main">
  └─ Primary page content

<aside role="complementary">
  └─ Sidebar content

<footer role="contentinfo">
  └─ Site footer
```

### Heading Structure

```
Every page must have:
├─ One <h1> (Page title)
├─ Multiple <h2> (Major sections)
├─ <h3> for subsections
└─ No skipped levels
```

---

## Mobile-First Considerations

### Touch Target Sizes

```
Minimum: 44px × 44px (iOS guideline)
Recommended: 48px × 48px (Material Design)

Spacing between targets: 8px minimum

Examples:
├─ Buttons: 48px height
├─ Form inputs: 48px height
├─ Navigation items: 48px height
└─ Icon buttons: 44px × 44px
```

### Mobile Typography Adjustments

```
Reduce font sizes by 20-25% on mobile:
├─ Heading 1: 2.25rem → 1.875rem
├─ Heading 2: 1.875rem → 1.5rem
├─ Heading 3: 1.5rem → 1.25rem
└─ Body: 1rem (unchanged)

Increase line height by 10% for readability:
├─ Body text: 1.5 → 1.65
└─ Headings: 1.25 → 1.375
```

### Mobile Layout Patterns

```
Stack vertically:
├─ Multi-column grids → Single column
├─ Sidebar → Below main content
└─ Horizontal navigation → Hamburger menu

Reduce spacing:
├─ Section spacing: 3rem → 2rem
├─ Card padding: 1.5rem → 1rem
└─ Grid gaps: 1.5rem → 1rem
```

---

## Print Styles (Future Enhancement)

```css
@media print {
  /* Hide non-essential elements */
  header, nav, aside, footer,
  .no-print { display: none; }
  
  /* Optimize for print */
  body {
    font-size: 12pt;
    line-height: 1.5;
    color: #000;
    background: #fff;
  }
  
  /* Page breaks */
  h1, h2, h3 {
    page-break-after: avoid;
  }
  
  /* Links */
  a[href]:after {
    content: " (" attr(href) ")";
  }
}
```

---

## Implementation Checklist

### Phase 1: Typography
- [ ] Define all heading classes
- [ ] Set up body text classes
- [ ] Establish line height scale
- [ ] Test readability on all devices

### Phase 2: Color
- [ ] Implement semantic color tokens
- [ ] Test contrast ratios (WCAG AA)
- [ ] Verify dark mode consistency
- [ ] Document color usage

### Phase 3: Spacing
- [ ] Define spacing scale
- [ ] Apply consistent margins/padding
- [ ] Test responsive spacing
- [ ] Document spacing patterns

### Phase 4: Components
- [ ] Build button variants
- [ ] Create card components
- [ ] Design form elements
- [ ] Implement badges

### Phase 5: States
- [ ] Define all interactive states
- [ ] Test keyboard navigation
- [ ] Verify focus indicators
- [ ] Document state patterns

### Phase 6: Testing
- [ ] Cross-browser testing
- [ ] Mobile device testing
- [ ] Accessibility audit
- [ ] Performance testing

---

**Document Version**: 1.0  
**Last Updated**: 2026-01-09  
**Companion Document**: [`design_system_enhancement_proposal.md`](plans/design_system_enhancement_proposal.md)
