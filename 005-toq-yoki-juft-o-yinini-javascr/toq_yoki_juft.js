// Toq yoki juft o'yini
const tanlar = [
  'toq', 'juft', 'toq',
  'toq', 'juft',
];
const sizning = [4, 7, 2, 9, 6];
let ball = 0;
for (let i = 0; i < tanlar.length; i++) {
  const komp = (i * 5 + 2) % 10;
  const jami = sizning[i] + komp;
  const toq = jami % 2 === 1;
  const sizda = tanlar[i] === 'toq';
  if (toq === sizda) ball++;
  console.log('raund', i + 1, jami);
}
console.log('Ball:', ball);
