/* How to Use: this app's own guide topics and tour steps. The offline topic comes from js/tour.js.
   Format and writing rules: app-howto-tour skill. Test after any change: python scripts/check_howto.py <app>.
   Tours only point. None may start a case or an exam, rate a card, write a note, export, import or reset. */
window.HOWTO = {
  app: 'MindPlan',
  prefix: 'mindplan-',
  shared: ['offline'],
  quick: ['around', 'study', 'cases', 'exam', 'review', 'display', 'backup'],
  topics: [   // shared: true lists a topic under The basics
    {
      id: 'study', title: 'Study a topic', summary: 'Study Guide, revision and flashcards',
      body: [
        'Tap **Study** to open the Study Guide. It has 11 topics on the National Mental Health Strategic Plan, the Mental Health Act and its rules (IRR). Every section shows the page it comes from.',
        { list: ['**High-Yield Revision** gives you the short version of each topic.', '**Flashcards** ask you to recall the answer first. The cards you find hard come back sooner.', '**Quick reference** lists acronyms, agencies, indicators and targets.'] },
        'All of these are in the menu under Study.',
        { note: 'The Plan covers 2019 to 2023. Its targets are historical and do not show current results.' }
      ],
      tour: [
        { quick: true, at: '#/studyguide', target: ['main .study-topic-list summary', 'main .study-topic-list'], title: 'Choose a topic', text: 'The Study Guide has 11 topics. Use this list to move from one to another.' },
        { at: '#/revision', target: 'main h1', title: 'The short version', text: 'High-Yield Revision has the main points of each topic, for a quick review.' },
        { at: '#/flashcards', target: 'main [data-action="reveal"]', title: 'Recall, then check', text: 'Answer in your head first, then reveal and say how hard it was. Hard cards come back sooner.' }
      ]
    },
    {
      id: 'cases', title: 'Work through a case', summary: '10 fictional policy cases',
      body: [
        { steps: ['Tap **Cases** and choose one. Each shows about how long it takes.', 'Read the situation and make your decisions.', 'Read the feedback, plan the response, then see the debrief.'] },
        'Your progress is saved on this device. **Case progression**, in the menu, shows what to take next.',
        { note: 'The cases are fictional and are not clinical protocols.' }
      ],
      tour: [
        { quick: true, at: '#/cases', target: 'main [data-case]', title: 'Try a case', text: 'Each case gives you a situation in the community or hospital and asks what you would do.' }
      ]
    },
    {
      id: 'exam', title: 'Practise for an exam', summary: 'Questions, timed exam, oral and OSCE',
      body: [
        'Tap **Exam** and pick a set:',
        { list: ['**Learn as you go**: an explanation right after each answer.', '**30-item revision bank** and **IRR questions**: ready-made sets.', '**Exam simulation**: a timed exam.', '**Explain your reasoning**: short answers you check yourself.'] },
        'For viva practice, open **Oral exam and OSCE** in the menu. It has single stations, a mock oral and a timed circuit.'
      ],
      tour: [
        { quick: true, at: '#/assessment', target: 'main [data-assess-start="practice"]', title: 'Practise questions', text: 'Start here for an explanation after every answer. The timed exam is lower on this screen.' },
        { at: '#/oral', target: 'main h1', title: 'Oral exam and OSCE', text: 'Answer out loud, then compare with the model answer. There are single stations and a timed circuit.' }
      ]
    },
    {
      id: 'review', title: 'Know what to study next', summary: 'Study plan, review queue and progress',
      body: [
        '**Study plan** fits your review into the minutes you have today.',
        '**Review queue** puts due flashcards, missed questions, unfinished cases and topics you have not reviewed in one list.',
        '**My progress** shows which cases you have completed.'
      ],
      tour: [
        { quick: true, at: '#/studyplan', target: '#dailyMinutes', title: 'Plan your day', text: 'Choose how many minutes you have. The app suggests what to do first.' },
        { at: '#/reviewqueue', target: 'main h1', title: 'One list to review', text: 'Due flashcards, missed questions and unfinished cases are gathered here, most important first.' }
      ]
    },
    {
      id: 'around', shared: true, title: 'Find your way around', summary: 'Menu, search, back and forward',
      body: [
        'Tap **☰** at the top left to open the menu. Every screen is listed there. On a laptop, the menu is already open at the left.',
        'The **search** button looks through the whole app. On a keyboard, press **/** to search.',
        'The **arrows** at the top go back and forward, like in a browser.'
      ],
      tour: [
        { quick: true, home: true, target: ['#menuButton', { sel: '#sidenav', title: 'Your menu', text: 'Every screen in the app is listed here.', look: true }], title: 'Open the menu', text: 'Every screen in the app is in this menu.', act: 'Tap ☰ to open it.', try: true },
        { quick: true, panel: 'menu', target: ['#sidenav [data-page="how-to-use"]', { sel: '#menuButton', text: 'Open this menu and tap How to Use whenever you want this tour again, or just one part of it.' }], title: 'This guide lives here', text: 'Open How to Use whenever you want this tour again, or just one part of it.' },
        { quick: true, home: true, target: ['#searchToggle', '#searchBox'], title: 'Search everything', text: 'Not sure where something is? Search looks through the whole app.' },
        { home: true, target: '.histnav', title: 'Back and forward', text: 'These arrows return you to the screen you were on, at the same spot.' }
      ]
    },
    {
      id: 'display', shared: true, title: 'Text size and dark mode', summary: 'Make it comfortable to read',
      body: ['Tap **Aa** at the top right to choose a text size and **Match device**, **Light** or **Dark**.', 'Your choice is remembered on this device.'],
      tour: [
        { quick: true, home: true, target: '#themeToggle', title: 'Make it easy to read', text: 'Change the text size or switch to dark mode here.' }
      ]
    },
    {
      id: 'backup', shared: true, title: 'Back up and move to a new phone', summary: 'Your data stays on this device',
      body: [
        'Your answers, notes and progress are saved **only in this browser, on this device**. Clearing your browser data or deleting the app icon can erase them.',
        { steps: ['Tap **Back up your data** at the bottom of any screen.', 'Tap **Export all learning data** and keep the file somewhere safe.', 'On the new phone, open the same screen, tap **Import backup** and choose that file.'] },
        { note: 'The file is not encrypted and can include your notes and oral exam drafts, so share it with care. Importing replaces the matching records on that device.' }
      ],
      tour: [
        { quick: true, at: '#/progress', target: 'main [data-action="export-all"]', title: 'Keep a backup', text: 'Your learning data is saved only on this device. Export it before you change phones or delete the app icon.' }
      ]
    },
    {
      id: 'install', shared: true, title: 'Install it on your phone or laptop', summary: 'Open it like any other app',
      body: [
        { h: 'iPhone and iPad' }, { steps: ['Open the app’s link in **Safari**.', 'Tap the **Share** button (the square with an arrow).', 'Scroll down and tap **Add to Home Screen**, then **Add**.'] },
        { h: 'Android' }, { steps: ['Open the link in **Chrome**.', 'Tap **⋮** at the top right.', 'Tap **Install app** or **Add to Home screen**.'] },
        { h: 'Laptop (Chrome or Edge)' }, { steps: ['Open the link.', 'Click the install icon at the right end of the address bar, then **Install**.'] },
        { note: 'On iPhone and iPad, the Home Screen app and Safari keep separate data. Install first, then always open it from the icon. If you already have progress in Safari, export it there and import it in the installed app.' }
      ]
    },
    {
      id: 'updates', shared: true, title: 'Updates and problems', summary: 'Get the latest version or report an error',
      body: ['The app updates itself when you open it with internet. If something looks old or odd, close it fully and open it again, twice if needed.', '**What’s new** in the menu lists every change.', 'Found a mistake? Email **isaymotion@gmail.com** with a screenshot and a short description.']
    }
  ]
};
