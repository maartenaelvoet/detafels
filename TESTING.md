# Testing Guide - De Tafels

## Quick Start Testing

### 1. Start the Application
```bash
python app.py
```

The app should start on `http://localhost:5000`

### 2. Basic Functionality Tests

#### Test 1: Homepage
- [ ] Homepage loads correctly
- [ ] Question count selector displays options (5, 10, 15, 20, 30)
- [ ] "Start Oefenen!" button is visible and styled
- [ ] Info box shows all three bullet points

#### Test 2: Practice Flow
- [ ] Click "Start Oefenen!" redirects to `/practice`
- [ ] First question displays (e.g., "2 × 8 = ?")
- [ ] Progress bar shows "Vraag 1 van X"
- [ ] Answer input field is focused and accepts numbers
- [ ] Submit button works and moves to next question
- [ ] Progress bar updates correctly

#### Test 3: Results - Perfect Score
- [ ] Complete all questions with correct answers
- [ ] Result page shows 100% score
- [ ] "🏆 Geweldig! 🏆" celebration message appears
- [ ] Time taken is displayed correctly
- [ ] No task wheel appears for perfect score
- [ ] "Opnieuw Oefenen" button redirects to homepage

#### Test 4: Results - Imperfect Score
- [ ] Answer at least one question incorrectly
- [ ] Result page shows correct percentage (e.g., 9/10 = 90%)
- [ ] "Goed Gedaan! 💪" message appears
- [ ] Task wheel JSON is displayed
- [ ] Task list shows specific tasks
- [ ] Missed questions section shows incorrect answers
- [ ] Time is displayed correctly

### 3. Edge Case Tests

#### Test 5: Session Handling
- [ ] Try accessing `/practice` directly (should redirect to homepage)
- [ ] Try accessing `/result` directly (should redirect to homepage)
- [ ] Complete a session, then use browser back button
- [ ] Use browser forward button during practice

#### Test 6: Input Validation
- [ ] Submit empty answer (HTML5 validation should prevent)
- [ ] Submit text instead of number (HTML5 validation should prevent)
- [ ] Submit decimal/negative numbers
- [ ] Very large numbers

#### Test 7: Different Question Counts
- [ ] Test with 5 questions
- [ ] Test with 10 questions (default)
- [ ] Test with 20 questions
- [ ] Test with 30 questions
- [ ] Verify progress bar accuracy for each

### 4. UI/UX Tests

#### Test 8: Responsive Design
- [ ] Test on desktop (1920x1080)
- [ ] Test on laptop (1366x768)
- [ ] Test on tablet (768x1024)
- [ ] Test on mobile (375x667)
- [ ] Check text readability at all sizes
- [ ] Check button sizes on touch devices

#### Test 9: Visual Elements
- [ ] Gradient background displays correctly
- [ ] Cards have proper shadows and rounded corners
- [ ] Buttons have hover effects
- [ ] Progress bar animates smoothly
- [ ] Emojis display correctly
- [ ] Colors are child-friendly and appealing

#### Test 10: User Experience
- [ ] Tab key navigation works
- [ ] Enter key submits answers
- [ ] Auto-focus on answer input works
- [ ] Input clears between questions
- [ ] Loading/transitions feel smooth
- [ ] No console errors in browser

### 5. Timing Tests

#### Test 11: Time Tracking
- [ ] Complete session quickly (< 30 seconds)
- [ ] Complete session slowly (> 2 minutes)
- [ ] Verify time format (seconds only vs. minutes + seconds)
- [ ] Check if time tracks across page refreshes (should not persist)

### 6. Content Tests

#### Test 12: Question Generation
- [ ] Questions use tables 1-10 only
- [ ] No obvious duplicate questions in single session
- [ ] Random order of questions
- [ ] All multiplication operations use "×" symbol

#### Test 13: Task Wheel Content
- [ ] Tasks are in Dutch
- [ ] Tasks include fun activities
- [ ] Tasks mention retry suggestions
- [ ] JSON format is valid and readable
- [ ] Different tasks on different sessions

### 7. Browser Compatibility

#### Test 14: Multiple Browsers
- [ ] Chrome/Edge (Chromium)
- [ ] Firefox
- [ ] Safari
- [ ] Mobile Safari
- [ ] Mobile Chrome

## Known Limitations

- No persistent storage (sessions clear on server restart)
- No user accounts or progress tracking
- Limited to multiplication only
- Fixed table range (1-10)
- No sound effects or animations
- Session data not encrypted (not needed for educational app)

## Performance Benchmarks

- Homepage load: < 100ms
- Question generation: < 10ms
- Page transitions: < 50ms
- No memory leaks in long sessions

## Future Improvements (Optional)

- [ ] Add sound effects for correct/incorrect answers
- [ ] Implement animations for transitions
- [ ] Add option to select specific tables
- [ ] Include division practice
- [ ] Add user profiles (with database)
- [ ] Track historical progress
- [ ] Add difficulty levels
- [ ] Implement keyboard shortcuts
- [ ] Add dark mode
- [ ] Internationalization (English version)

## Bug Reporting

If you find any issues during testing:

1. Note the exact steps to reproduce
2. Include browser and OS information
3. Check browser console for JavaScript errors
4. Check terminal for Python errors
5. Note the session state if possible

## Testing Checklist Summary

**Critical Path** (Must work):
- ✓ Start session from homepage
- ✓ Answer all questions
- ✓ View results
- ✓ Restart session

**Important** (Should work):
- ✓ Session validation
- ✓ Score calculation
- ✓ Time tracking
- ✓ Task wheel generation

**Nice to have** (Good UX):
- ✓ Responsive design
- ✓ Visual feedback
- ✓ Smooth transitions
- ✓ Edge case handling

